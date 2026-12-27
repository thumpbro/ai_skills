#!/usr/bin/env python3
"""Prepara el paquete personal de Claude o calcula la huella de su contenido."""

import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


SKIP_DIRS = {"__pycache__", "node_modules", "venv"}
SKIP_SUFFIXES = {".pyc", ".pyo", ".tmp", ".swp"}
PRIVATE_SUFFIXES = {".key", ".p12", ".pfx", ".jks", ".kdbx"}
PRIVATE_NAMES = {"id_rsa", "id_ed25519", "credentials.json", "secrets.json",
                 "service-account.json", "token.json", "cookies.sqlite"}
PRIVATE_VALUE = re.compile(
    rb"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----|"
    rb"\bgh[pousr]_[A-Za-z0-9]{35,}\b|\bgithub_pat_[A-Za-z0-9_]{52,}\b|"
    rb"\bsk-ant-api\d{2}-[A-Za-z0-9_-]{30,}|\bsk-proj-[A-Za-z0-9_-]{40,}"
)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
KNOWN_RESOURCES = {"assets", "scripts", "references", "resources", "examples", "templates"}


def skill_name(document):
    lines = document.decode("utf-8-sig").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("SKILL.md requiere frontmatter YAML.")
    header = lines[1:lines.index("---", 1)]
    fields = [line for line in header if line.startswith("name:")]
    if len(fields) != 1:
        raise ValueError("SKILL.md debe declarar un único name.")
    match = re.fullmatch(r"""name:[ \t]*(?:([a-z0-9-]+)|'([a-z0-9-]+)'|"([a-z0-9-]+)")(?:[ \t]+\#.*)?[ \t]*""", fields[0])
    name = next((v for v in match.groups() if v), "") if match else ""
    if len(name) > 64 or not SLUG.fullmatch(name):
        raise ValueError("El name del skill debe ser un identificador portable de hasta 64 caracteres.")
    if not re.search(r"^description:(?:[ \t]+\S|[ \t]*\n[ \t]+\S)", "\n".join(header), re.M):
        raise ValueError("Falta description en el frontmatter de SKILL.md.")
    return name


def ignored(part):
    return part.startswith(".") or part in SKIP_DIRS or Path(part).suffix in SKIP_SUFFIXES


def check_path(relative):
    if any("\\" in name or ":" in name or any(ord(c) < 32 for c in name)
           for name in relative.parts):
        raise ValueError(f"Ruta no portable en el skill: {relative!s}")
    if relative.name.lower() in PRIVATE_NAMES or relative.suffix.lower() in PRIVATE_SUFFIXES:
        raise ValueError(f"Archivo potencialmente privado. Revisa el original antes de empaquetar: {relative}")


def approved_file(path, root, name):
    relative = path.relative_to(root)
    check_path(relative)
    if path.is_symlink():
        target = path.resolve(strict=True)
        if target.is_relative_to(root):
            inside = target.relative_to(root)
            check_path(inside)
            if any(ignored(part) for part in inside.parts) or inside.as_posix() == "agents/openai.yaml":
                raise ValueError(f"Enlace a un archivo excluido: {relative}")
        else:
            # Recurso declarado por thump-handoff que vive en otro skill instalado.
            allowed = Path.home() / ".agents/skills/handoff-doc/SKILL.md"
            if (name, relative.as_posix(), target) != ("thump-handoff", "references/original.md", allowed):
                raise ValueError(f"Enlace fuera del skill: {relative}")
            if skill_name(target.read_bytes()) != "handoff-doc":
                raise ValueError("La dependencia enlazada no declara name: handoff-doc.")
        path = target
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError(f"Se requiere un archivo regular: {relative}")
    data = path.read_bytes()
    if PRIVATE_VALUE.search(data):
        raise ValueError(f"Posible credencial en {relative}. Revisa el original antes de empaquetar.")
    mode = 0o755 if path.stat().st_mode & 0o111 else 0o644
    return relative.as_posix(), mode, data


def collect(source):
    root = source.expanduser().resolve(strict=True)
    main = root / "SKILL.md"
    if main.is_symlink() or not main.is_file():
        raise ValueError("La fuente debe contener un SKILL.md regular.")
    name = skill_name(main.read_bytes())
    if root.name != name and not re.fullmatch(r"skill-[0-9a-fA-F-]{32,36}", root.name):
        alias = root.parent / name
        if not (name.startswith("thump-") and alias.is_symlink() and alias.resolve() == root):
            raise ValueError(f"La carpeta {root.name} no coincide con name: {name}.")
    entries = []

    def walk_error(error):
        raise error

    for parent, dirs, files in os.walk(root, onerror=walk_error):
        parent = Path(parent)
        dirs[:] = sorted(d for d in dirs if not ignored(d))
        for directory in dirs:
            if (parent / directory).is_symlink():
                raise ValueError(f"Enlace a directorio sin empaquetar: {(parent / directory).relative_to(root)}")
        for filename in files:
            path = parent / filename
            if ignored(filename) or path.relative_to(root).as_posix() == "agents/openai.yaml":
                continue
            entries.append(approved_file(path, root, name))

    entries.sort(key=lambda entry: entry[0])
    included = {item[0] for item in entries}
    for link in re.findall(r"\]\(([^)\s]+)\)", main.read_text(encoding="utf-8-sig")):
        url = urlsplit(link.strip("<>"))
        if url.scheme or url.netloc or not url.path:
            continue
        local = PurePosixPath(unquote(url.path))
        if local.parts and (local.parts[0] in KNOWN_RESOURCES or (root / local).exists()):
            ref = local.as_posix()
            if ref not in included and not any(p.startswith(ref + "/") for p in included):
                raise ValueError(f"SKILL.md enlaza un recurso fuera del paquete: {link}")
    return name, entries


def content_digest(name, entries):
    digest = hashlib.sha256(name.encode("utf-8") + b"\0")
    for path, mode, data in entries:
        digest.update(f"{mode:o}\0{path}\0{len(data)}\0".encode("utf-8"))
        digest.update(data)
    return digest.hexdigest()


def write_package(directory, name, entries, extension="zip"):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / (name + "." + extension)
    with tempfile.NamedTemporaryFile(dir=directory, prefix=".thump-", delete=False) as temp:
        staging = Path(temp.name)
    try:
        with zipfile.ZipFile(staging, "w") as archive:
            for path, mode, data in entries:
                info = zipfile.ZipInfo(f"{name}/{path}", (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (stat.S_IFREG | mode) << 16
                archive.writestr(info, data)
        with zipfile.ZipFile(staging) as archive:
            if archive.testzip() is not None:
                raise ValueError("Falló la verificación del ZIP.")
        zip_digest = hashlib.sha256(staging.read_bytes()).hexdigest()
        os.replace(staging, target)
        return target, zip_digest
    finally:
        staging.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--format", choices=("zip", "skill"), default="zip", help="ZIP para altas; .skill para reemplazos desde la app de Claude.")
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output-dir", type=Path)
    action.add_argument("--fingerprint", action="store_true")
    args = parser.parse_args()
    try:
        root = args.source.expanduser()
        if root.name == "SKILL.md":
            root = root.parent
        root = root.resolve(strict=True)
        name, entries = collect(root)
        result = {"name": name, "sha256": content_digest(name, entries), "files": len(entries)}
        if args.output_dir:
            dest = args.output_dir.expanduser().resolve()
            if dest.is_relative_to(root):
                raise ValueError("El directorio de salida debe estar fuera del skill.")
            path, zip_digest = write_package(dest, name, entries, args.format)
            result.update(zip=str(path), zip_sha256=zip_digest)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        print(f"No se pudo preparar el skill: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
