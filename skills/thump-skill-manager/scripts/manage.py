#!/usr/bin/env python3
"""Gestiona enlaces personales a una sola fuente de un Agent Skill en macOS."""
import argparse
from contextlib import contextmanager
from datetime import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
from tempfile import NamedTemporaryFile, mkdtemp


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("plan", "install", "update", "status", "remove"))
    parser.add_argument("name", help="Nombre exacto del frontmatter")
    parser.add_argument("--source", type=Path, required=True, help="Carpeta canónica o su SKILL.md")
    parser.add_argument("--project", type=Path, action="append", default=[],
                        help="Inspeccionar también enlaces existentes de este proyecto. Repetible.")
    parser.add_argument("--for", dest="operation", choices=("install", "update", "remove"),
                        help="Operación que se quiere simular con plan (por defecto install)")
    parser.add_argument("--expect", choices=("present", "absent"),
                        help="Con status, verificar instalación (por defecto) o retiro")
    parser.add_argument("--adopt-identical", action="store_true",
                        help="Al instalar o actualizar, respaldar copias físicas idénticas y enlazarlas")
    parser.add_argument("--previous-source", type=Path, action="append", default=[],
                        help="Reparar únicamente enlaces rotos que resuelvan a esta fuente anterior conocida.")
    parser.add_argument("--archive-source", action="store_true",
                        help="Al retirar, mover al archivo reversible una fuente activa en un perfil")
    parser.add_argument("--confirm", metavar="NOMBRE", help="Confirmación requerida para remove")
    parser.add_argument("--profiles-home", type=Path, default=Path.home(),
                        help="Directorio de perfiles para una prueba aislada")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.name) or len(args.name) > 64:
        parser.error("El nombre debe tener hasta 64 letras minúsculas, números y guiones.")
    if args.operation and args.command != "plan":
        parser.error("--for solo se utiliza con plan.")
    if args.expect and args.command != "status":
        parser.error("--expect solo se utiliza con status.")
    if args.command == "remove" and args.confirm != args.name:
        parser.error("Para retirar este skill hace falta --confirm " + args.name)
    op = args.operation or ("install" if args.command == "plan" else args.command)
    if args.archive_source and op != "remove":
        parser.error("--archive-source solo se utiliza para un retiro.")
    if args.adopt_identical and op not in ("install", "update"):
        parser.error("--adopt-identical solo se utiliza para instalar o actualizar.")
    if args.previous_source and op not in ("install", "update"):
        parser.error("--previous-source solo se utiliza para instalar o actualizar.")
    return args, op


def canonical(args, op):
    source = args.source.expanduser()
    if source.name == "SKILL.md":
        source = source.parent
    source = source.resolve()
    if (op == "remove" or args.expect == "absent") and not source.exists() and source.name == args.name:
        return source
    lines = (source / "SKILL.md").read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        raise ValueError("Falta el frontmatter de SKILL.md.")
    header = lines[1:lines.index("---", 1)]
    pattern = r"""name:[ \t]*(?:([a-z0-9-]+)|'([a-z0-9-]+)'|"([a-z0-9-]+)")(?:[ \t]+#.*)?[ \t]*"""
    names = [next(g for g in m.groups() if g) for line in header
             for m in [re.fullmatch(pattern, line)] if m]
    if names != [args.name]:
        raise ValueError("El nombre del frontmatter no coincide con " + args.name)
    return source


def targets(home, source, name, projects, remembered):
    profiles = [
        ("Agentes compartidos", home / ".agents/skills"),
        ("Codex / ChatGPT local", home / ".codex/skills"),
        ("Claude Code", home / ".claude/skills"),
        ("Antigravity", home / ".gemini/config/skills"),
    ]
    for label, folder in (("Antigravity IDE (perfil anterior)", ".gemini/antigravity/skills"),
                          ("Gemini CLI", ".gemini/skills"),
                          ("Cursor", ".cursor/skills")):
        if (home / folder).is_dir():
            profiles.append((label, home / folder))
    known_projects = [p for p in remembered if p.is_dir()]
    if home == Path.home() or home in Path.cwd().parents:
        known_projects.append(Path.cwd())
    known_projects.extend(projects)
    if source.parent.name == "Skills":
        known_projects.append(source.parent.parent)
    seen_projects = []
    for project in dict.fromkeys(p.expanduser().resolve() for p in known_projects):
        if not project.is_dir():
            raise ValueError("No existe el proyecto " + str(project))
        for folder in (".agents/skills", ".agent/skills", ".claude/skills", ".cursor/skills",
                       ".github/skills", ".codex/skills", ".gemini/skills"):
            root = project / folder
            if os.path.lexists(root / name):
                profiles.append(("Proyecto " + project.name + " · " + folder, root))
                if project not in seen_projects:
                    seen_projects.append(project)
    result = {}
    for label, root in profiles:
        result.setdefault(root.resolve() / name, label)
    return result, seen_projects


def same_tree(left, right):
    """Compara todos los objetos por ruta, tipo, permisos, destino de enlace y bytes."""
    def entries(root):
        result = {}
        def scan(directory):
            for path in directory.iterdir():
                mode = path.lstat().st_mode
                detail = b""
                if stat.S_ISLNK(mode):
                    detail = os.fsencode(os.readlink(path))
                elif stat.S_ISDIR(mode):
                    scan(path)
                elif stat.S_ISREG(mode):
                    digest = hashlib.sha256()
                    with path.open("rb") as reader:
                        for chunk in iter(lambda: reader.read(131072), b""):
                            digest.update(chunk)
                    detail = digest.digest()
                else:
                    raise ValueError("Tipo de archivo no comparable: " + str(path))
                result[path.relative_to(root)] = (mode, detail)
        scan(root)
        return result
    return entries(left) == entries(right)


def inspect(path, source):
    if path.is_symlink():
        try:
            target = path.resolve()
        except RuntimeError:
            return "enlace circular"
        if target == source:
            return "vinculado"
        return "otro enlace" if path.exists() else "enlace roto"
    if not path.exists():
        return "ausente"
    if path == source:
        return "fuente activa"
    if path.is_dir() and source.is_dir() and same_tree(path, source):
        return "copia idéntica"
    return "contenido independiente"


@contextmanager
def skill_lock(storage, name):
    directory = storage / "locks"
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / (name + ".lock")).open("a") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def archive(path, storage, name):
    root = storage / "archive" / name
    root.mkdir(parents=True, exist_ok=True)
    unique = mkdtemp(prefix=datetime.now().strftime("%Y%m%d-%H%M%S-"), dir=root)
    backup = Path(unique) / path.name
    path.rename(backup)
    print("Respaldo reversible:", backup)
    return backup


def remember_projects(index, projects):
    """Guardar solo raíces donde se observó una instalación de proyecto."""
    index.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", dir=index.parent, delete=False, encoding="utf-8") as temp:
        tmp = Path(temp.name)
        try:
            json.dump([str(p) for p in projects], temp, ensure_ascii=False)
            temp.flush()
            os.replace(tmp, index)
        finally:
            if tmp.exists():
                tmp.unlink()


def link_depth(path):
    depth = 0
    while path.is_symlink():
        target = path.parent / os.readlink(path)
        path = target.parent.resolve() / target.name
        depth += 1
        if depth > 64:
            raise ValueError("Cadena de enlaces demasiado larga: " + str(path))
    return depth


def manage(args, op, source, home, storage):
    index = storage / "projects" / (args.name + ".json")
    remembered = []
    if index.is_file():
        data = json.loads(index.read_text(encoding="utf-8"))
        if not isinstance(data, list) or not all(isinstance(s, str) and Path(s).is_absolute() for s in data):
            raise ValueError("Registro local de proyectos inválido: " + str(index))
        remembered = [Path(s) for s in data]
    paths, projects = targets(home, source, args.name, args.project, remembered)
    states = {p: inspect(p, source) for p in paths}
    old_targets = {}
    previous = [p.expanduser().resolve() for p in getattr(args, "previous_source", [])]
    if any(p.name != args.name for p in previous):
        raise ValueError("La fuente anterior debe corresponder a la misma skill.")
    for path, state in states.items():
        if state == "enlace roto" and path.resolve() in previous:
            states[path] = "enlace anterior verificado"
            old_targets[path] = os.readlink(path)
    for p, state in states.items():
        print(f"{paths[p]} · {state} · {p}")
    print("Claude para Mac / Cowork · requiere comprobar la copia privada en la cuenta.")
    if op == "status":
        valid = ("ausente",) if args.expect == "absent" else ("vinculado", "fuente activa")
        return int(any(v not in valid for v in states.values()))

    allowed = {"vinculado", "ausente", "fuente activa"}
    if op in ("install", "update"):
        allowed.add("enlace anterior verificado")
    if args.adopt_identical:
        allowed.add("copia idéntica")
    if any(state not in allowed for state in states.values()):
        print("Revisión necesaria: hay destinos independientes, enlaces ajenos o copias físicas. "
              "Para una copia idéntica, install --adopt-identical crea un respaldo antes de enlazar.",
              file=sys.stderr)
        return 1
    active = source in paths and states[source] == "fuente activa"
    if op == "remove" and active and not args.archive_source:
        print("La fuente sigue activa en un perfil. Agrega --archive-source para retirarla "
              "con respaldo reversible.", file=sys.stderr)
        return 1
    if args.command == "plan":
        if op == "remove":
            print(f"Plan: retirar {sum(v == 'vinculado' for v in states.values())} enlaces y "
                  f"archivar {int(active)} fuentes activas.")
        else:
            print(f"Plan: crear {sum(v == 'ausente' for v in states.values())} enlaces y "
                  f"respaldar y adoptar {sum(v == 'copia idéntica' for v in states.values())} copias.")
        return 0
    if projects and projects != remembered:
        remember_projects(index, projects)

    if op == "remove":
        # Capturar antes de retirar: Claude Code puede apuntar a Codex y éste a la fuente.
        links = {p: os.readlink(p) for p in paths if states[p] == "vinculado"}
        for path in sorted(links, key=link_depth, reverse=True):
            expected = links[path]
            if not path.is_symlink() or os.readlink(path) != expected:
                raise ValueError("Cambió un enlace durante el retiro: " + str(path))
            path.unlink()
        if active:
            archive(source, storage, args.name)
        if any(os.path.lexists(p) for p in paths):
            raise ValueError("Persisten registros locales del skill; vuelve a revisar el estado.")
        print("Retiro local verificado en los destinos revisados.")
        return 0

    for path, state in states.items():
        if state in ("vinculado", "fuente activa"):
            continue
        backup = None
        if state == "enlace anterior verificado":
            # Una cadena puede quedar reparada al actualizar primero su enlace intermedio.
            if path.is_symlink() and os.readlink(path) == old_targets[path] and path.resolve() == source:
                continue
            if not path.is_symlink() or os.readlink(path) != old_targets[path] or path.exists():
                raise ValueError("Cambió el enlace anterior durante la reparación: " + str(path))
            with NamedTemporaryFile(dir=path.parent, prefix=".thump-link-", delete=False) as handle:
                temporary = Path(handle.name)
            temporary.unlink()
            try:
                temporary.symlink_to(source, target_is_directory=True)
                os.replace(temporary, path)
            finally:
                temporary.unlink(missing_ok=True)
            continue
        if state == "copia idéntica":
            if path.is_symlink() or not same_tree(path, source):
                raise ValueError("Cambió una copia antes de poder respaldarla: " + str(path))
            backup = archive(path, storage, args.name)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.symlink_to(source, target_is_directory=True)
        except OSError:
            if backup and not os.path.lexists(path):
                backup.rename(path)
            raise
    for path in paths:
        if not (path / "SKILL.md").samefile(source / "SKILL.md"):
            raise ValueError("No se pudo verificar " + str(path))
    print(f"{args.name} · {len(paths)} destinos locales verificados contra {source}")
    return 0


def main():
    args, op = arguments()
    home = args.profiles_home.expanduser().resolve()
    storage = home / "Library/Application Support/Thump/skill-manager"
    try:
        if args.command in ("plan", "status"):
            return manage(args, op, canonical(args, op), home, storage)
        with skill_lock(storage, args.name):
            return manage(args, op, canonical(args, op), home, storage)
    except (OSError, ValueError, RuntimeError) as exc:
        print("Operación incompleta:", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
