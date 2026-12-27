"""Pruebas locales de instrucciones, sin perfiles ni servicios reales."""
import json
import io
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import distribution
import preferences as pref
import registry


class Editing(unittest.TestCase):
    def setUp(self):
        self.old = pref.render("1.1.0", "Quita repeticiones.")
        self.new = pref.render("1.2.0", "Conserva las cifras.")
        self.receipt = {"block_sha256": pref.digest(self.old)}

    def test_preserve_surroundings(self):
        for tail in ("", "\n7. Una regla ajena.\n", "\r\n\r\n8. á ☕  "):
            text = "Mi texto anterior  \r\n  6. " + self.old + tail
            self.assertEqual(pref.replace(text, self.new, self.receipt), text.replace(self.old, self.new))

    def test_missing_duplicate_or_manual(self):
        for s in ("", "Otra preferencia", self.old + " Cambio mío.", self.old + "\n" + self.old,
                  self.old + "\n" + pref.LEGACY + "texto", "Mi texto " + self.old):
            with self.subTest(s=s), self.assertRaises(ValueError):
                pref.replace(s, self.new, self.receipt)

    def test_initial(self):
        for old in (pref.LEGACY + "texto.", self.old + "\nSegunda línea."):
            initial = {"text": old, "sha256": pref.digest(old)}
            self.assertEqual(pref.replace("6. " + old, self.new, {}, initial), "6. " + self.new)
            for altered in (old + " más", old.replace("texto", "otro") + "!", old + "\n" + old):
                with self.assertRaises(ValueError):
                    pref.replace(altered, self.new, {}, initial)
            with self.assertRaises(ValueError):
                pref.replace(old, self.new, self.receipt, initial)
            with self.assertRaises(ValueError):
                pref.replace(old, self.new, {}, dict(initial, sha256="0" * 64))

    def test_limit_and_invalid_summary(self):
        with self.assertRaises(ValueError):
            pref.replace("😀\n" + self.old, self.new, self.receipt, limit=len(self.new) + 2)
        for summary in ("", "x\ny", "x\r", "x\u2028y", " "):
            with self.assertRaises(ValueError):
                pref.render("1.1.0", summary)

    def test_readback(self):
        entry = {"desired": "present", "generation": 1, "instructions": {"claude": self.receipt}}
        data = dict(summary="Conserva las cifras.", before=self.old, observed=self.new)
        for bad in (data, dict(data, outside_unchanged=False), dict(data, outside_unchanged=True, observed=self.old)):
            with self.assertRaises(ValueError):
                pref.operation(entry, "claude", "hash", "1.2.0", bad, True)

    def test_retries(self):
        entry = {"desired": "present", "generation": 1, "instructions": {"claude": self.receipt}}
        data = dict(summary="Conserva las cifras.", before=self.old)
        plan = pref.operation(entry, "claude", "hash", "1.2.0", data)
        self.assertTrue(plan["changed"])
        self.assertFalse(pref.operation(entry, "claude", "hash", "1.2.0",
                                       dict(data, before=plan["block"]))["changed"])


class Tracking(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.root = self.home / pref.NAME
        self.root.mkdir()
        (self.root / "SKILL.md").write_text(
            '---\nname: thump-writing\ndescription: Redacción.\nmetadata:\n  version: "1.1.0"\n---\n')
        self.skills = {}
        registry.change(self.skills, SimpleNamespace(action="track", name=pref.NAME, source=self.root))
        self.entry = self.skills[pref.NAME]
        self.sha = distribution.fingerprints(self.root)["github_sha256"]
        self.block = pref.render("1.1.0", "Redacción breve.")
        self.payload = dict(before=self.block, observed=self.block, summary="Redacción breve.", outside_unchanged=True)

    def act(self, action, target="chatgpt", **updates):
        args = SimpleNamespace(name=pref.NAME, action=action, sha256=self.sha, destination=target)
        with patch("sys.stdin", io.StringIO(json.dumps(dict(self.payload, **updates)))):
            return registry.change(self.skills, args)

    def test_partial_confirmation_and_retry(self):
        manifest = distribution.prepare(self.root, self.home / "delivery")
        self.assertEqual(manifest["required_instructions"], ["chatgpt", "claude"])
        for dest in pref.TARGETS:
            self.assertFalse(self.act("plan-instructions", dest)["changed"])
            self.act("confirm-instructions", dest)
            states = pref.audit(self.entry, self.sha)
            self.assertFalse(states["chatgpt"]["pending"])
            self.assertEqual(states["claude"]["pending"], dest == "chatgpt")
        self.assertNotIn("Redacción breve", json.dumps(self.skills))
        self.act("pending-instructions", "claude")
        row = registry.audit_record(pref.NAME, self.entry, self.home, [])
        self.assertTrue(row["instructions_pending"])
        self.assertFalse(row["instructions"]["chatgpt"]["pending"])
        self.act("confirm-instructions", "claude")
        self.assertFalse(registry.audit_record(pref.NAME, self.entry, self.home, [])["instructions_pending"])

    def test_resource_changes_even_same_version(self):
        for dest in pref.TARGETS:
            self.act("confirm-instructions", dest)
        (self.root / "references").mkdir()
        (self.root / "references/patrones.md").write_text("Nuevo patrón.")
        with self.assertRaises(ValueError):
            self.act("confirm-instructions")
        row = registry.audit_record(pref.NAME, self.entry, self.home, [])
        self.assertTrue(all(i["pending"] for i in row["instructions"].values()))
        self.assertTrue(row["pending"])

    def test_disagreeing_summary(self):
        self.act("confirm-instructions")
        other = pref.render("1.1.0", "Otro texto.")
        with self.assertRaises(ValueError):
            self.act("confirm-instructions", "claude", summary="Otro texto.", before=other, observed=other)

    def test_retired_excluded(self):
        registry.change(self.skills, SimpleNamespace(name=pref.NAME, action="retire"))
        with self.assertRaises(ValueError):
            self.act("confirm-instructions")
        self.assertNotIn("instructions", registry.audit_record(pref.NAME, self.entry, self.home, []))


if __name__ == "__main__":
    unittest.main()
