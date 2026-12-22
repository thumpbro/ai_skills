#!/usr/bin/env python3
"""Create only missing context documents. Dry-run by default; no external dependencies."""
import argparse
from datetime import date
import json
from pathlib import Path
import sys

NAMES = ('AGENTS.md', 'MEMORY.md', 'LESSONS.md', 'VALIDATION.md', 'BACKLOG.md',
         'ARCHITECTURE.md', 'UI_GUIDE.md')
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def inspect(root):
    entries = list(root.iterdir())
    states, conflicts = {}, []
    for name in NAMES:
        variants = [p for p in entries if p.name.casefold() == name.casefold()]
        if any(p.name != name for p in variants):
            conflicts.append({'document': name, 'reason': 'noncanonical_name', 'found': [p.name for p in variants]})
        elif variants and (variants[0].is_symlink() or not variants[0].is_file()):
            conflicts.append({'document': name, 'reason': 'not_a_regular_file'})
        else:
            states[name] = 'preserved' if variants else 'would_create'
    return states, conflicts


def initialize(root, project_name, when, apply=False):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('La raíz debe ser una carpeta de proyecto existente.')
    when = date.fromisoformat(when).isoformat()
    title = ' '.join((project_name or root.name).split())
    if not title:
        raise ValueError('El nombre del proyecto no puede estar vacío.')
    states, conflicts = inspect(root)
    if conflicts:
        return {'root': str(root), 'mode': 'apply' if apply else 'dry-run',
                'documents': states, 'conflicts': conflicts, 'written': [], 'ok': False}
    # Validate every template before creating any file. Existing files are not opened for writing.
    content = {}
    for name, state in states.items():
        if state == 'would_create':
            template = (ASSETS / name).read_text(encoding='utf-8')
            content[name] = template.replace('{{PROJECT_NAME}}', title).replace('{{DATE}}', when)
    written = []
    if apply:
        for name, body in content.items():
            try:
                with (root / name).open('xb') as target:
                    target.write(body.encode('utf-8'))
            except FileExistsError:
                # Another process created the path after inspection. Never truncate or follow it.
                if (root / name).is_symlink() or not (root / name).is_file():
                    states[name] = 'blocked_concurrent'
                    conflicts.append({'document': name, 'reason': 'not_a_regular_file_after_inspection'})
                else:
                    states[name] = 'preserved_concurrent'
            else:
                states[name] = 'created'
                written.append(name)
    return {'root': str(root), 'mode': 'apply' if apply else 'dry-run',
            'documents': states, 'conflicts': conflicts, 'written': written, 'ok': not conflicts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True, type=Path, help='Raíz existente del proyecto autorizado.')
    parser.add_argument('--date', required=True, help='Fecha local del usuario, formato YYYY-MM-DD.')
    parser.add_argument('--project-name', help='Nombre legible; por defecto, nombre de la carpeta.')
    parser.add_argument('--apply', action='store_true', help='Crear sólo faltantes; por defecto no escribe nada.')
    args = parser.parse_args()
    try:
        result = initialize(args.root, args.project_name, args.date, args.apply)
    except (OSError, ValueError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['ok'] else 2


if __name__ == '__main__':
    sys.exit(main())
