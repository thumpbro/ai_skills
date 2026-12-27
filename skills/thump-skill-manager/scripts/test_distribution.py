"""Pruebas aisladas: ninguna credencial, cuenta ni perfil real se modifica."""
from contextlib import redirect_stdout, redirect_stderr
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

sys.dont_write_bytecode = True
import distribution
import manage
import package_claude
import registry


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="thump-distribution-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.name = "thump-example"
        self.source = self.root / "sources" / self.name
        self.source.mkdir(parents=True)
        (self.source / "SKILL.md").write_text(
            '---\nname: thump-example\ndescription: Example workflow.\nmetadata:\n  version: "1.0.0"\n---\n\nUse [guide](assets/guide.md).\n')
        (self.source / "assets").mkdir()
        (self.source / "assets/guide.md").write_text("Original guidance.\n")
        (self.source / "agents").mkdir()
        (self.source / "agents/openai.yaml").write_text('interface:\n  display_name: "Example"\n')
        (self.source / "scripts").mkdir()
        (self.source / "scripts/example.py").write_text("print('Example')\n")
        (self.source / "scripts/example.py").chmod(0o755)
        self.repo = self.root / "repository"
        self.repo.mkdir()
        self.run_git("init", "-q", "-b", "main")
        self.run_git("config", "user.name", "Skill tests")
        self.run_git("config", "user.email", "tests@example.invalid")
        self.run_git("config", "commit.gpgsign", "false")
        self.run_git("remote", "add", "origin", "https://github.com/thumpbro/ai_skills.git")
        self.git_dir = self.repo / ".git"
        self.write_snapshot()
        self.head = self.commit()

    def run_git(self, *args):
        result = subprocess.run(["git", "-C", str(self.repo), *args], capture_output=True)
        if result.returncode:
            raise RuntimeError(result.stderr.decode())
        return result.stdout.decode().strip()

    def write_snapshot(self):
        destination = self.repo / "skills" / self.name
        if destination.exists():
            shutil.rmtree(destination)
        _, entries, _ = distribution.collect(self.source)
        for path, mode, data in entries:
            p = destination / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            p.chmod(mode)
        self.other = {"name": "thump-other", "version": "7.0.0", "custom": [1, 2, 3]}
        (self.repo / "catalog.json").write_text(json.dumps({
            "schema": 1, "collection": "Thump",
            "skills": [distribution.catalog_entry(self.source), self.other]}))
        (self.repo / "README.md").write_text(
            "# Skills\n\n| Skill | Version | Use |\n|---|---|---|\n"
            "| [thump-example](skills/thump-example/SKILL.md) | 1.0.0 | Example |\n"
            "| [thump-other](skills/thump-other/SKILL.md) | 7.0.0 | Preserve |\n")

    def commit(self):
        self.run_git("add", ".")
        self.run_git("commit", "-qm", "Fixture snapshot")
        head = self.run_git("rev-parse", "HEAD")
        self.run_git("update-ref", "refs/remotes/origin/main", head)
        return head

    def entry(self):
        return {"source": str(self.source), "desired": "present", "generation": 1}

    def confirm_claude(self, entry):
        digest = distribution.fingerprints(self.source)["claude_sha256"]
        registry.change({self.name: entry}, SimpleNamespace(
            action="confirm", name=self.name, sha256=digest, export_sha256=digest,
            evidence="export", url="https://claude.ai/plugins/id/test", note="Compared"))

    def confirm_github(self, entry, digest=None):
        digest = digest or distribution.fingerprints(self.source)["github_sha256"]
        registry.change({self.name: entry}, SimpleNamespace(
            action="confirm-github", name=self.name, sha256=digest,
            git_dir=self.git_dir, commit=self.head))

    def install_local(self, previous=None, command="install"):
        home = self.root / "home"
        args = SimpleNamespace(command=command, name=self.name, project=[],
                               previous_source=previous or [], adopt_identical=False,
                               archive_source=False, expect=None)
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = manage.manage(args, "update" if command == "plan" else "install",
                                 self.source, home, home / "manager-state")
        return code, home

    def test_named_sibling_alias_preserves_portable_identity(self):
        folder = self.source.rename(self.source.parent / "Composición de ejemplo")
        self.source.symlink_to(folder.name)
        self.assertEqual(distribution.verify_git(folder, self.git_dir, self.head)["name"], self.name)
        self.assertEqual(registry.fingerprint(folder, self.name),
                         distribution.fingerprints(self.source)["claude_sha256"])

    def test_other_sibling_target_does_not_allow_a_mismatched_folder(self):
        folder = self.source.rename(self.source.parent / "Another name")
        self.source.symlink_to(self.root)
        with self.assertRaises(ValueError):
            distribution.collect(folder)

    def test_prepared_packages_preserve_source_and_have_distinct_metadata(self):
        before = {p.relative_to(self.source): p.read_bytes()
                  for p in self.source.rglob("*") if p.is_file()}
        output = self.root / "delivery"
        result = distribution.prepare(self.source, output, self.git_dir, self.head)
        with zipfile.ZipFile(result["claude_package"]) as archive:
            self.assertNotIn(self.name + "/agents/openai.yaml", archive.namelist())
            self.assertEqual(archive.read(self.name + "/assets/guide.md"), b"Original guidance.\n")
        self.assertTrue((output / "github/skills/thump-example/agents/openai.yaml").is_file())
        self.assertEqual(before, {p.relative_to(self.source): p.read_bytes()
                                 for p in self.source.rglob("*") if p.is_file()})
        self.assertFalse((output / "github/skills/thump-example/SKILL.md").stat().st_mode & 0o222)

    def test_delivery_cannot_overwrite_the_editable_source(self):
        with self.assertRaises(ValueError):
            distribution.prepare(self.source, self.source / "delivery")

    def test_delivery_cannot_overwrite_an_existing_package(self):
        output = self.root / "delivery"
        distribution.prepare(self.source, output)
        with self.assertRaises(ValueError):
            distribution.prepare(self.source, output)

    def test_metadata_edit_changes_only_github_fingerprint(self):
        before = distribution.fingerprints(self.source)
        (self.source / "agents/openai.yaml").write_text('interface:\n  display_name: "Updated"\n')
        after = distribution.fingerprints(self.source)
        self.assertEqual(before["claude_sha256"], after["claude_sha256"])
        self.assertNotEqual(before["github_sha256"], after["github_sha256"])

    def test_non_thump_skills_are_not_selected_for_publication(self):
        source = self.root / "external"
        source.mkdir()
        (source / "SKILL.md").write_text('---\nname: external\ndescription: Example.\n---\nText.\n')
        with self.assertRaises(ValueError):
            distribution.fingerprints(source)

    def test_possible_credentials_block_preparation(self):
        (self.source / "assets/private.txt").write_text("ghp_" + "A" * 40)
        with self.assertRaises(ValueError):
            distribution.prepare(self.source, self.root / "delivery")
        self.assertFalse((self.root / "delivery").exists())

    def test_unknown_directory_symlinks_block_preparation(self):
        (self.source / "assets/linked").symlink_to(self.repo, target_is_directory=True)
        with self.assertRaises(ValueError):
            distribution.fingerprints(self.source)

    def test_exact_published_content_is_verified(self):
        result = distribution.verify_git(self.source, self.git_dir, self.head)
        self.assertEqual(result["verified_files"], 4)
        self.assertEqual(result["repository"], "thumpbro/ai_skills")

    def test_work_repository_is_rejected(self):
        self.run_git("remote", "set-url", "origin", "https://github.com/work/ai_skills.git")
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)

    def test_unpublished_or_stale_commit_is_rejected(self):
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, "a" * 40)

    def test_git_revision_options_are_not_accepted_as_commits(self):
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, "--all")

    def test_missing_resource_prevents_confirmation(self):
        (self.repo / "skills" / self.name / "assets/guide.md").unlink()
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)

    def test_obsolete_published_resource_prevents_confirmation(self):
        (self.repo / "skills" / self.name / "obsolete.md").write_text("Old resource")
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)
        plan = distribution.prepare(self.source, self.root / "delivery", self.git_dir, self.head)
        self.assertEqual(plan["obsolete_github_paths"], ["skills/thump-example/obsolete.md"])

    def test_modified_resource_prevents_confirmation(self):
        (self.repo / "skills" / self.name / "assets/guide.md").write_text("Remote edit")
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)

    def test_script_executable_mode_is_checked(self):
        (self.repo / "skills" / self.name / "scripts/example.py").chmod(0o644)
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)

    def test_catalog_cannot_claim_a_different_version(self):
        path = self.repo / "catalog.json"
        data = json.loads(path.read_text())
        data["skills"][0]["version"] = "0.0.0"
        path.write_text(json.dumps(data))
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git(self.source, self.git_dir, self.head)

    def test_metadata_update_preserves_unrelated_entries_and_readme_rows(self):
        path = self.source / "SKILL.md"
        path.write_text(path.read_text().replace('"1.0.0"', '"1.1.0"'))
        update = distribution.repository_metadata(self.source, self.git_dir, self.head)
        catalog = json.loads(update["catalog.json"])
        self.assertEqual(catalog["skills"][1], self.other)
        self.assertEqual(catalog["skills"][0]["version"], "1.1.0")
        self.assertIn(b"| 7.0.0 | Preserve |", update["README.md"])
        self.assertIn(b"| 1.1.0 | Example |", update["README.md"])

    def test_duplicate_catalog_entries_are_not_silently_replaced(self):
        path = self.repo / "catalog.json"
        data = json.loads(path.read_text())
        data["skills"].append(data["skills"][0])
        path.write_text(json.dumps(data))
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.repository_metadata(self.source, self.git_dir, self.head)

    def test_folded_descriptions_are_preserved_in_the_catalog(self):
        path = self.source / "SKILL.md"
        path.write_text(path.read_text().replace(
            "description: Example workflow.", "description: >\n  Example workflow\n  over multiple lines."))
        self.assertEqual(distribution.catalog_entry(self.source)["description"],
                         "Example workflow over multiple lines.")

    def test_registry_follows_the_real_source_instead_of_a_desktop_alias(self):
        skills = self.root / "Skills"
        state = skills / "Estado/distribucion.json"
        state.parent.mkdir(parents=True)
        state.write_text('{"schema": 1, "skills": {}}')
        fake_script = skills / "thump-skill-manager/scripts/registry.py"
        fake_script.parent.mkdir(parents=True)
        fake_script.write_text("# fixture")
        env = dict(os.environ)
        env.pop("THUMP_SKILL_REGISTRY", None)
        with patch.object(registry, "__file__", str(fake_script)), patch.dict(os.environ, env, clear=True):
            self.assertEqual(registry.default_registry(), state)

    def test_claude_receipt_does_not_confirm_github(self):
        entry = self.entry()
        self.confirm_claude(entry)
        self.assertFalse(registry.audit_claude(self.name, entry)["pending"])
        self.assertTrue(registry.audit_github(self.name, entry)["pending"])

    def test_github_receipt_does_not_confirm_claude(self):
        entry = self.entry()
        self.confirm_github(entry)
        self.assertFalse(registry.audit_github(self.name, entry)["pending"])
        self.assertTrue(registry.audit_claude(self.name, entry)["pending"])

    def test_source_change_reopens_both_destinations(self):
        entry = self.entry()
        self.confirm_github(entry)
        self.confirm_claude(entry)
        (self.source / "assets/guide.md").write_text("Changed locally")
        self.assertTrue(registry.audit_github(self.name, entry)["pending"])
        self.assertTrue(registry.audit_claude(self.name, entry)["pending"])

    def test_stale_delivery_digest_cannot_be_confirmed(self):
        entry = self.entry()
        with self.assertRaises(ValueError):
            self.confirm_github(entry, "0" * 64)
        self.assertNotIn("github", entry)

    def test_live_checkout_comparison_detects_remote_drift(self):
        entry = self.entry()
        self.confirm_github(entry)
        (self.repo / "skills" / self.name / "assets/guide.md").write_text("Changed remotely")
        self.head = self.commit()
        self.assertTrue(registry.audit_github(self.name, entry, self.git_dir)["pending"])

    def test_complete_state_requires_all_destinations(self):
        entry = self.entry()
        self.confirm_github(entry)
        self.confirm_claude(entry)
        code, home = self.install_local()
        self.assertEqual(code, 0)
        self.assertFalse(registry.audit_record(self.name, entry, home, [], self.git_dir)["pending"])

    def test_a_known_stale_link_chain_is_repaired_without_copying(self):
        home = self.root / "home"
        codex = home / ".codex/skills" / self.name
        claude = home / ".claude/skills" / self.name
        old = home / "Desktop/Skills" / self.name
        codex.parent.mkdir(parents=True)
        claude.parent.mkdir(parents=True)
        codex.symlink_to(old, target_is_directory=True)
        claude.symlink_to(codex, target_is_directory=True)
        code, _ = self.install_local([old])
        self.assertEqual(code, 0)
        self.assertTrue(codex.samefile(self.source))
        self.assertTrue(claude.samefile(self.source))
        self.assertTrue((home / ".agents/skills" / self.name).is_symlink())

    def test_unknown_broken_links_are_preserved(self):
        home = self.root / "home"
        target = home / ".codex/skills" / self.name
        target.parent.mkdir(parents=True)
        target.symlink_to(self.root / "unknown")
        code, _ = self.install_local()
        self.assertEqual(code, 1)
        self.assertEqual(target.readlink(), self.root / "unknown")

    def test_repair_plan_does_not_mutate_links(self):
        home = self.root / "home"
        target = home / ".codex/skills" / self.name
        old = home / "Desktop/Skills" / self.name
        target.parent.mkdir(parents=True)
        target.symlink_to(old)
        code, _ = self.install_local([old], command="plan")
        self.assertEqual(code, 0)
        self.assertEqual(target.readlink(), old)
        self.assertFalse((home / ".agents").exists())

    def test_retirement_requires_files_and_catalog_to_be_absent(self):
        with self.assertRaises(ValueError):
            distribution.verify_git_absent(self.name, self.git_dir, self.head)
        shutil.rmtree(self.repo / "skills" / self.name)
        self.head = self.commit()
        with self.assertRaises(ValueError):
            distribution.verify_git_absent(self.name, self.git_dir, self.head)
        path = self.repo / "catalog.json"
        path.write_text(json.dumps({"schema": 1, "skills": [self.other]}))
        self.head = self.commit()
        result = distribution.verify_git_absent(self.name, self.git_dir, self.head)
        self.assertEqual(result["commit"], self.head)


if __name__ == "__main__":
    unittest.main(verbosity=2)
