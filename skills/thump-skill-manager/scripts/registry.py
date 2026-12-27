#!/usr/bin/env python3
"""Inventario y comprobantes independientes de Claude y del GitHub personal."""

import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

sys.dont_write_bytecode = True
import manage
import distribution
import preferences


def default_registry():
    override = os.environ.get("THUMP_SKILL_REGISTRY")
    if override:
        return Path(override).expanduser()
    # Resolver el registro junto a la fuente real, incluso cuando Desktop sea un alias de Finder.
    source_registry = Path(__file__).resolve().parents[2] / "Estado/distribucion.json"
    if source_registry.is_file():
        return source_registry
    project = Path.home() / "Desktop/MCBrokers/Skills"
    if project.is_dir():
        return project / "Estado/distribucion.json"
    return Path.home() / "Library/Application Support/Thump/skills/registry.json"


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def skill_name(value):
    if len(value) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise argparse.ArgumentTypeError("Usa el nombre exacto del skill en minúsculas.")
    return value


def sha256(value):
    if not re.fullmatch(r"[0-9a-fA-F]{64}", value):
        raise argparse.ArgumentTypeError("Se requiere una huella SHA-256 de 64 caracteres.")
    return value.lower()


def claude_url(value):
    url = urlsplit(value)
    if (url.scheme != "https" or url.hostname != "claude.ai" or
            url.username or url.password or url.port not in (None, 443) or url.path in ("", "/")):
        raise argparse.ArgumentTypeError("Usa la dirección HTTPS de la ficha privada en claude.ai.")
    return value


def fingerprint(source, name):
    if not source.is_dir():
        raise ValueError("Falta la fuente en {}. Comprueba si cambió de nombre o ubicación.".format(source))
    helper = Path(__file__).resolve().with_name("package_claude.py")
    run = subprocess.run([sys.executable, str(helper), "--source", str(source), "--fingerprint"],
                         capture_output=True, text=True)
    if run.returncode:
        raise ValueError(run.stderr.strip() or "Falló el cálculo de huella para {}".format(source))
    data = json.loads(run.stdout)
    if data["name"] != name:
        raise ValueError("La fuente declara {} y el registro corresponde a {}.".format(data["name"], name))
    return sha256(data["sha256"])


def read_registry(path):
    if path.is_symlink():
        raise ValueError("El archivo del inventario debe ser un archivo regular: {}".format(path))
    if not path.exists():
        return {"schema": 1, "skills": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != 1 or not isinstance(data.get("skills"), dict):
        raise ValueError("El formato del inventario es desconocido. Se conserva el archivo.")
    return data


def save_registry(path, data):
    staging = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, prefix=".thump-registry-",
                                         encoding="utf-8", delete=False) as output:
            staging = Path(output.name)
            json.dump(data, output, ensure_ascii=False, indent=2, sort_keys=True)
            output.write("\n")
            output.flush()
            os.fsync(output.fileno())
        os.replace(staging, path)
    finally:
        if staging is not None:
            staging.unlink(missing_ok=True)


def known(skills, name):
    if name not in skills:
        raise ValueError("No se ha registrado {}. Usa track con su fuente.".format(name))
    return skills[name]


def set_intent(entry, desired, source):
    if entry.get("desired") != desired or entry.get("source") != str(source):
        entry["generation"] = entry.get("generation", 0) + 1
        entry.update(desired=desired, source=str(source), intent_at=timestamp())


def change(skills, args):
    if args.action == "track":
        source = args.source.expanduser().resolve(strict=True)
        fingerprint(source, args.name)
        entry = skills.setdefault(args.name, {})
        set_intent(entry, "present", source)
        return
    entry = known(skills, args.name)
    if args.action in ("plan-instructions", "confirm-instructions", "pending-instructions"):
        if args.name != preferences.NAME or entry["desired"] != "present":
            raise ValueError("Solo se gestionan instrucciones para thump-writing activa.")
        if args.action == "pending-instructions":
            entry.setdefault("instructions_pending", {})[args.destination] = timestamp()
            return
        source = Path(entry["source"])
        info = distribution.catalog_entry(source)
        sha = distribution.fingerprints(source)["github_sha256"]
        if info["name"] != args.name or args.sha256 != sha:
            raise ValueError("La fuente cambió. Prepara otra entrega.")
        confirm = args.action == "confirm-instructions"
        data = json.load(sys.stdin)
        result = preferences.operation(entry, args.destination, sha, info["version"], data, confirm)
        if not confirm:
            return result
        if distribution.fingerprints(source)["github_sha256"] != sha:
            raise ValueError("La fuente cambió durante la comprobación.")
        result.update(observed_at=timestamp(), evidence="ui-readback")
        entry.setdefault("instructions", {})[args.destination] = result
        entry.get("instructions_pending", {}).pop(args.destination, None)
        return
    if args.action == "retire":
        set_intent(entry, "absent", entry["source"])
        return
    if args.action in ("confirm-github", "confirm-github-removed"):
        desired = "present" if args.action == "confirm-github" else "absent"
        if entry["desired"] != desired:
            raise ValueError("La confirmación de GitHub no coincide con la intención registrada.")
        if desired == "present":
            verified = distribution.verify_git(Path(entry["source"]), args.git_dir, args.commit)
            if args.sha256 != verified["github_sha256"]:
                raise ValueError("La fuente cambió desde la preparación de la entrega de GitHub.")
        else:
            verified = distribution.verify_git_absent(args.name, args.git_dir, args.commit)
        entry["github"] = {"state": desired, "observed_at": timestamp(),
                           "generation": entry["generation"], "evidence": "git-content",
                           "repository": verified["repository"], "branch": verified["branch"],
                           "commit": verified["commit"]}
        if desired == "present":
            entry["github"]["sha256"] = verified["github_sha256"]
        return
    expected = "present" if args.action == "confirm" else "absent"
    if entry["desired"] != expected:
        raise ValueError("La confirmación no coincide con la intención registrada para {}.".format(args.name))
    receipt = {"state": expected, "observed_at": timestamp(), "evidence": args.evidence,
               "generation": entry["generation"]}
    if args.url:
        receipt["url"] = args.url
    elif entry.get("claude", {}).get("url"):
        receipt["url"] = entry["claude"]["url"]
    if args.note:
        receipt["note"] = args.note
    if expected == "present":
        if args.sha256 != fingerprint(Path(entry["source"]), args.name):
            raise ValueError("La fuente cambió. Vuelve a preparar y verificar el paquete actual.")
        if args.evidence == "export":
            if args.export_sha256 != args.sha256:
                raise ValueError("Compara la huella del contenido exportado con la del paquete actual.")
        elif args.export_sha256 is not None:
            raise ValueError("Usa el método export para registrar una comparación de contenido.")
        receipt["sha256"] = args.sha256
    entry["claude"] = receipt


def audit_claude(name, entry):
    desired = entry["desired"]
    receipt = entry.get("claude", {})
    row = {"name": name, "desired": desired, "source": entry["source"], "pending": True}
    if receipt:
        row["last_receipt"] = receipt
    if desired == "present":
        try:
            row["source_sha256"] = fingerprint(Path(entry["source"]), name)
        except (OSError, ValueError) as error:
            row["detail"] = str(error)
            return row
    if receipt.get("state") != desired or receipt.get("generation") != entry["generation"]:
        row["detail"] = "Pendiente verificar la presencia en Claude." if desired == "present" else "Pendiente verificar la baja en Claude."
    elif desired == "present" and row["source_sha256"] != receipt.get("sha256"):
        row["detail"] = "La fuente cambió desde el último comprobante de Claude."
    else:
        row["pending"] = False
        if desired == "absent":
            result = "Baja verificada en la interfaz"
        elif receipt["evidence"] == "export":
            result = "Contenido exportado y comparado"
        else:
            result = "Carga del paquete confirmada en la interfaz"
        row["detail"] = "{} el {}.".format(result, receipt["observed_at"])
    return row


def audit_github(name, entry, git_dir=None):
    if not name.startswith("thump-"):
        return {"pending": False, "detail": "Fuera de la colección Thump de GitHub."}
    receipt = entry.get("github", {})
    result = {"pending": True, "last_receipt": receipt}
    try:
        current = distribution.fingerprints(Path(entry["source"])) if entry["desired"] == "present" else {}
        if git_dir is not None:
            head = distribution.git(git_dir, "rev-parse", "refs/remotes/origin/main").decode().strip()
            if entry["desired"] == "present":
                distribution.verify_git(Path(entry["source"]), git_dir, head)
            else:
                distribution.verify_git_absent(name, git_dir, head)
            result.update(pending=False, detail="Contenido cotejado con main descargado: " + head,
                          checked_commit=head)
            return result
        if (receipt.get("state") != entry["desired"] or
                receipt.get("generation") != entry["generation"] or
                receipt.get("repository") != distribution.REPOSITORY or
                receipt.get("branch") != distribution.BRANCH):
            result["detail"] = "Pendiente publicar y verificar GitHub."
        elif entry["desired"] == "present" and receipt.get("sha256") != current["github_sha256"]:
            result["detail"] = "La fuente cambió desde el último comprobante de GitHub."
        else:
            result.update(pending=False, detail="Último contenido verificado en {} el {}. Refresca origin/main para revisar cambios remotos.".format(
                receipt["commit"], receipt["observed_at"]))
    except (OSError, ValueError, RuntimeError, StopIteration) as error:
        result["detail"] = str(error)
    return result


def audit_record(name, entry, home, projects, git_dir=None):
    row = audit_claude(name, entry)
    row["claude_pending"] = row["pending"]
    row["github"] = audit_github(name, entry, git_dir)
    row["github_pending"] = row["github"]["pending"]
    local = []
    source = Path(entry["source"])
    try:
        index = home / "Library/Application Support/Thump/skill-manager/projects" / (name + ".json")
        saved = json.loads(index.read_text(encoding="utf-8")) if index.is_file() else []
        if not isinstance(saved, list) or not all(isinstance(item, str) and Path(item).is_absolute() for item in saved):
            raise ValueError("Inventario de proyectos locales inválido: {}".format(index))
        paths, _ = manage.targets(home, source, name, projects, [Path(item) for item in saved])
        for path, label in paths.items():
            state = manage.inspect(path, source)
            if state == "vinculado" and not (path / "SKILL.md").is_file():
                state = "enlace a fuente ausente"
            ok = state == "ausente" if entry["desired"] == "absent" else state in ("vinculado", "fuente activa")
            local.append({"profile": label, "path": str(path), "status": state, "pending": not ok})
    except (OSError, RuntimeError, ValueError) as error:
        local.append({"profile": "Perfiles locales", "status": str(error), "pending": True})
    row["instructions_pending"] = False
    if name == preferences.NAME and entry["desired"] == "present":
        try:
            sha = distribution.fingerprints(source)["github_sha256"]
        except (OSError, ValueError, RuntimeError):
            sha = None
        row["instructions"] = preferences.audit(entry, sha)
        for target in entry.get("instructions_pending", {}):
            if target in row["instructions"]:
                row["instructions"][target]["pending"] = True
        row["instructions_pending"] = any(v["pending"] for v in row["instructions"].values())
    row["local"] = local
    row["pending"] = row["instructions_pending"] or row["claude_pending"] or row["github_pending"] or any(result["pending"] for result in local)
    return row


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    path_arg = argparse.ArgumentParser(add_help=False)
    path_arg.add_argument("--registry", type=Path, default=argparse.SUPPRESS)
    parser.add_argument("--registry", type=Path, default=argparse.SUPPRESS)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("plan-instructions", "confirm-instructions", "pending-instructions"):
        command = commands.add_parser(action, parents=[path_arg])
        command.add_argument("name", choices=(preferences.NAME,))
        command.add_argument("--destination", choices=preferences.TARGETS, required=True)
        if action != "pending-instructions":
            command.add_argument("--sha256", type=sha256, required=True,
                                 help="github_sha256 actual. Datos de la interfaz por JSON en stdin.")
    for action in ("track", "retire", "confirm", "confirm-removed", "confirm-github", "confirm-github-removed", "audit"):
        command = commands.add_parser(action, parents=[path_arg])
        command.add_argument("name", type=skill_name, nargs="?" if action == "audit" else None)
        if action == "track":
            command.add_argument("--source", type=Path, required=True)
        if action in ("confirm", "confirm-removed"):
            command.add_argument("--evidence", choices=("ui", "export") if action == "confirm" else ("ui",), required=True)
            command.add_argument("--url", type=claude_url, required=action == "confirm")
            command.add_argument("--note", help="Detalle observado en la cuenta privada.")
        if action == "confirm":
            command.add_argument("--sha256", type=sha256, required=True, help="Huella de contenido preparada antes de la carga.")
            command.add_argument("--export-sha256", type=sha256, help="Huella calculada sobre el contenido descargado de Claude.")
        if action in ("confirm-github", "confirm-github-removed"):
            command.add_argument("--git-dir", type=Path, required=True)
            command.add_argument("--commit", required=True)
            if action == "confirm-github":
                command.add_argument("--sha256", type=sha256, required=True,
                                     help="Huella completa de GitHub, incluidos los metadatos de Codex.")
        if action == "audit":
            command.add_argument("--git-dir", type=Path,
                                 help="Cotejar con origin/main ya descargado; audit no hace peticiones de red.")
            command.add_argument("--json", action="store_true")
            command.add_argument("--profiles-home", type=Path, default=Path.home(),
                                 help="Directorio personal cuyos destinos locales se revisarán.")
            command.add_argument("--project", type=Path, action="append", default=[],
                                 help="Revisar también las instalaciones existentes en este proyecto.")
    return parser.parse_args()


def main():
    args = cli()
    path = getattr(args, "registry", None) or default_registry()
    path = path.expanduser().absolute()
    if args.action == "plan-instructions":
        print(json.dumps(change(read_registry(path)["skills"], args), ensure_ascii=False))
        return 0
    if args.action == "audit":
        skills = read_registry(path)["skills"]
        names = [args.name] if args.name else sorted(skills)
        home = args.profiles_home.expanduser().resolve()
        projects = args.project[:]
        mcb = home / "Desktop/MCBrokers"
        if mcb.is_dir():
            projects.append(mcb)
        rows = [audit_record(name, known(skills, name), home, projects, args.git_dir) for name in names]
        if args.json:
            print(json.dumps(rows, ensure_ascii=False))
        elif rows:
            for row in rows:
                print("{} · Claude Mac: {}".format(row["name"], row["detail"]))
                print("  GitHub: " + row["github"]["detail"])
                for dest, state in row.get("instructions", {}).items():
                    print("  Instrucciones de {} · {}".format(dest,
                          "pendientes" if state["pending"] else "verificadas " + state["observed_at"]))
                print("  " + " | ".join("{}: {}".format(dest["profile"], dest["status"]) for dest in row["local"]))
        else:
            print("El inventario todavía está vacío.")
        return int(not rows or any(row["pending"] for row in rows))
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    fd = os.open(str(lock), os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        data = read_registry(path)
        change(data["skills"], args)
        save_registry(path, data)
    print("{} · {} registrado en {}".format(args.name, args.action, path))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, argparse.ArgumentTypeError) as exc:
        print("No se pudo completar la operación: {}".format(exc), file=sys.stderr)
        sys.exit(2)
