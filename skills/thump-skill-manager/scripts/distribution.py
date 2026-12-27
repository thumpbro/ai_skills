#!/usr/bin/env python3
"""Prepara una entrega Thump y coteja su publicación en el GitHub personal."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

sys.dont_write_bytecode = True
import package_claude as package
import preferences

REPOSITORY = "thumpbro/ai_skills"
BRANCH = "main"
REMOTE_URLS = {
    "https://github.com/thumpbro/ai_skills",
    "https://github.com/thumpbro/ai_skills.git",
    "git@github.com:thumpbro/ai_skills.git",
    "ssh://git@github.com/thumpbro/ai_skills.git",
}


def collect(source):
    root = source.expanduser().resolve(strict=True)
    name, portable = package.collect(root)
    if not name.startswith("thump-"):
        raise ValueError("La distribución automática de GitHub solo cubre thump-*.")
    entries = list(portable)
    metadata = root / "agents/openai.yaml"
    if metadata.is_file():
        entries.append(package.approved_file(metadata, root, name))
    entries.sort(key=lambda item: item[0])
    return name, entries, portable


def fingerprints(source):
    name, entries, portable = collect(source)
    return {"name": name, "github_sha256": package.content_digest(name, entries),
            "claude_sha256": package.content_digest(name, portable),
            "github_files": len(entries), "claude_files": len(portable)}


def catalog_entry(source):
    name, entries, _ = collect(source)
    document = (source.resolve() / "SKILL.md").read_text(encoding="utf-8-sig")
    header = document.split("---", 2)[1]
    version = re.search(r"^\s+version:\s*[\"']?([^\"'\n]+)", header, re.M)
    lines = header.splitlines()
    index = next(i for i, line in enumerate(lines) if line.startswith("description:"))
    description = lines[index].split(":", 1)[1].strip().strip('"')
    if description in (">", ">-", "|", "|-"):
        block = []
        for line in lines[index + 1:]:
            if line and not line[0].isspace():
                break
            block.append(line.strip())
        description = (" " if description.startswith(">") else "\n").join(block).strip()
    return {"name": name, "version": version.group(1).strip() if version else None,
            "path": "skills/" + name, "description": description,
            "files": [{"path": path, "mode": oct(mode),
                       "sha256": hashlib.sha256(data).hexdigest()}
                      for path, mode, data in entries]}


def git(git_dir, *args, allow_missing=False):
    result = subprocess.run(["git", "--git-dir=" + str(git_dir), *args],
                            capture_output=True)
    if result.returncode:
        if allow_missing:
            return None
        raise ValueError("No se pudo leer el repositorio: " +
                         result.stderr.decode(errors="replace").strip())
    return result.stdout


def checked_revision(git_dir, commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Usa el SHA completo del commit publicado.")
    remote = git(git_dir, "remote", "get-url", "origin").decode().strip()
    if remote not in REMOTE_URLS:
        raise ValueError("El origen debe ser el GitHub personal thumpbro/ai_skills.")
    head = git(git_dir, "rev-parse", "--verify", "refs/remotes/origin/main",
               allow_missing=True)
    if head is None:
        raise ValueError("Falta origin/main. Ejecuta git fetch origin main:refs/remotes/origin/main.")
    if head.decode().strip() != commit:
        raise ValueError("El commit no coincide con la rama main descargada.")
    git(git_dir, "cat-file", "-e", commit + "^{commit}")


def verify_git(source, git_dir, commit):
    checked_revision(git_dir, commit)
    name, entries, _ = collect(source)
    prefix = "skills/" + name + "/"
    listing = git(git_dir, "ls-tree", "-rz", commit, "--", prefix)
    actual = {}
    for record in listing.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, sha = meta.decode().split()
        actual[path.decode()] = (mode, kind, sha)
    expected = {prefix + path for path, _, _ in entries}
    if set(actual) != expected:
        missing = sorted(expected - set(actual))
        extra = sorted(set(actual) - expected)
        raise ValueError("Archivos distintos en GitHub; faltan {} y sobran {}.".format(missing, extra))
    for path, mode, data in entries:
        full = prefix + path
        recorded_mode, kind, sha = actual[full]
        expected_mode = "100755" if mode & 0o111 else "100644"
        if kind != "blob" or recorded_mode != expected_mode:
            raise ValueError("Tipo o permisos diferentes en " + full)
        if git(git_dir, "cat-file", "blob", sha) != data:
            raise ValueError("El contenido publicado difiere en " + full)
    catalog = json.loads(git(git_dir, "show", commit + ":catalog.json"))
    matches = [item for item in catalog.get("skills", []) if item.get("name") == name]
    if matches != [catalog_entry(source)]:
        raise ValueError("catalog.json no coincide con la versión de " + name)
    return {**fingerprints(source), "repository": REPOSITORY, "branch": BRANCH,
            "commit": commit, "verified_files": len(entries),
            "url": "https://github.com/" + REPOSITORY + "/tree/" + commit + "/skills/" + name}


def verify_git_absent(name, git_dir, commit):
    if not re.fullmatch(r"thump-[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("La baja de GitHub requiere el nombre exacto de una Thump.")
    checked_revision(git_dir, commit)
    prefix = "skills/" + name + "/"
    if git(git_dir, "ls-tree", "-rz", commit, "--", prefix):
        raise ValueError("La skill sigue publicada en GitHub.")
    catalog = json.loads(git(git_dir, "show", commit + ":catalog.json"))
    if any(item.get("name") == name for item in catalog.get("skills", [])):
        raise ValueError("La skill sigue presente en catalog.json.")
    return {"repository": REPOSITORY, "branch": BRANCH, "commit": commit}


def repository_metadata(source, git_dir, commit):
    checked_revision(git_dir, commit)
    catalog = json.loads(git(git_dir, "show", commit + ":catalog.json"))
    if not isinstance(catalog, dict) or not isinstance(catalog.get("skills"), list):
        raise ValueError("El catálogo del repositorio tiene un formato desconocido.")
    replacement = catalog_entry(source)
    matches = [i for i, item in enumerate(catalog["skills"])
               if item.get("name") == replacement["name"]]
    if len(matches) > 1:
        raise ValueError("Hay entradas duplicadas para esta skill en GitHub.")
    catalog = copy.deepcopy(catalog)
    if matches:
        catalog["skills"][matches[0]] = replacement
    else:
        catalog["skills"].append(replacement)
    result = {"catalog.json": (json.dumps(catalog, ensure_ascii=False, indent=2) + "\n").encode()}
    readme = git(git_dir, "show", commit + ":README.md", allow_missing=True)
    if readme is not None:
        text = readme.decode()
        pattern = (r"(?m)^(\| \[" + re.escape(replacement["name"]) +
                   r"\]\([^\n]+?\) \| )[^|\n]*( \|[^\n]*\|)$")
        text, count = re.subn(pattern, lambda match: match[1] +
                             (replacement["version"] or "—") + match[2], text)
        if count > 1:
            raise ValueError("Hay filas duplicadas de esta skill en README.md.")
        if text.encode() != readme:
            result["README.md"] = text.encode()
    return result


def prepare(source, output, git_dir=None, commit=None):
    source = source.expanduser().resolve(strict=True)
    output = output.expanduser().resolve()
    if output == source or source in output.parents:
        raise ValueError("El paquete de entrega debe quedar fuera de la fuente editable.")
    if output.exists() and any(output.iterdir()):
        raise ValueError("Usa un directorio de entrega vacío para conservar los paquetes anteriores.")
    if (git_dir is None) != (commit is None):
        raise ValueError("--git-dir y --commit se utilizan juntos.")
    name, entries, portable = collect(source)
    metadata = repository_metadata(source, git_dir, commit) if git_dir else {}
    obsolete = []
    if git_dir:
        prefix = "skills/" + name + "/"
        published = git(git_dir, "ls-tree", "-rz", "--name-only", commit, "--", prefix)
        current = {prefix + path for path, _, _ in entries}
        obsolete = sorted(path.decode() for path in published.split(b"\0") if path and path.decode() not in current)
    output.mkdir(parents=True, exist_ok=True)
    archive, archive_sha = package.write_package(output, name, portable, "skill")
    archive.chmod(0o400)
    github_root = output / "github"
    for path, mode, data in entries:
        target = github_root / "skills" / name / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(mode & ~0o222)
    for path, data in metadata.items():
        target = github_root / path
        target.write_bytes(data)
        target.chmod(0o444)
    manifest = {**fingerprints(source), "repository": REPOSITORY, "branch": BRANCH,
                "prefix": "skills/" + name + "/", "base_commit": commit,
                "claude_package": str(archive), "package_sha256": archive_sha,
                "github_directory": str(github_root), "obsolete_github_paths": obsolete,
                "catalog_entry": catalog_entry(source)}
    if name == preferences.NAME:
        manifest["required_instructions"] = list(preferences.TARGETS)
    (output / "delivery.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fingerprint", "prepare", "verify-github"))
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path)
    parser.add_argument("--git-dir", type=Path)
    parser.add_argument("--commit")
    args = parser.parse_args()
    if args.action == "prepare":
        if args.output_dir is None:
            parser.error("prepare requiere --output-dir.")
        result = prepare(args.source, args.output_dir, args.git_dir, args.commit)
    elif args.action == "verify-github":
        if args.git_dir is None or args.commit is None:
            parser.error("verify-github requiere --git-dir y --commit.")
        result = verify_git(args.source, args.git_dir, args.commit)
    else:
        result = fingerprints(args.source)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, StopIteration, subprocess.SubprocessError) as error:
        print("Entrega pendiente: " + str(error), file=sys.stderr)
        sys.exit(2)
