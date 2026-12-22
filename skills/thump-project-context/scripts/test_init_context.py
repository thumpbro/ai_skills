"""Non-destructive initialization contract; runs in temporary projects only."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('context_initializer', Path(__file__).with_name('init_context.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class InitializationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='thump-context-test-')
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()

    def run_init(self, apply=True):
        return module.initialize(self.root, 'Proyecto de prueba', '2026-10-30', apply)

    def files(self):
        return {p.relative_to(self.root).as_posix(): p.read_bytes()
                for p in self.root.rglob('*') if p.is_file() and not p.is_symlink()}

    def test_preview_does_not_write(self):
        result = self.run_init(False)
        self.assertTrue(result['ok'])
        self.assertEqual(set(result['documents']), set(module.NAMES))
        self.assertEqual(list(self.root.iterdir()), [])

    def test_new_project_then_repeat_preserves_every_byte(self):
        result = self.run_init()
        self.assertTrue(result['ok'])
        self.assertEqual(set(result['written']), set(module.NAMES))
        before = self.files()
        self.assertEqual(set(before), set(module.NAMES))
        self.assertTrue(all(before.values()))
        repeated = self.run_init()
        self.assertEqual(repeated['written'], [])
        self.assertEqual(before, self.files())

    def test_all_existing_keep_original_bytes_and_timestamps(self):
        for i, name in enumerate(module.NAMES):
            (self.root / name).write_bytes(f'REGLA PARTICULAR {i}\r\nNO REEMPLAZAR\r\n'.encode())
        before, times = self.files(), {p.name: p.stat().st_mtime_ns for p in self.root.iterdir()}
        result = self.run_init()
        self.assertEqual(result['written'], [])
        self.assertEqual(before, self.files())
        self.assertEqual(times, {p.name: p.stat().st_mtime_ns for p in self.root.iterdir()})

    def test_partial_project_keeps_custom_and_nested_instructions(self):
        (self.root / 'AGENTS.md').write_bytes(b'Custom workflow\r\n')
        (self.root / 'MEMORY.md').write_bytes(b'RULE-77: preserve identifiers.\n')
        (self.root / 'frontend').mkdir()
        (self.root / 'frontend/AGENTS.md').write_bytes(b'Frontend-only instructions\n')
        before = self.files()
        result = self.run_init()
        self.assertEqual(set(result['written']), {'LESSONS.md', 'VALIDATION.md', 'BACKLOG.md', 'ARCHITECTURE.md', 'UI_GUIDE.md'})
        self.assertTrue(all(self.files()[name] == body for name, body in before.items()))

    def test_existing_others_only_adds_backlog(self):
        for name in module.NAMES:
            if name == 'BACKLOG.md':
                continue
            (self.root / name).write_bytes(b'Existing decision; do not replace.\r\n')
        before = self.files()
        result = self.run_init()
        self.assertEqual(result['written'], ['BACKLOG.md'])
        self.assertTrue(all(self.files()[name] == body for name, body in before.items()))
        saved = self.files()
        self.assertEqual(self.run_init()['written'], [])
        self.assertEqual(saved, self.files())

    def test_new_project_includes_pending_specialized_guides(self):
        self.run_init()
        self.assertEqual(set(self.files()), {
            'AGENTS.md', 'MEMORY.md', 'LESSONS.md', 'VALIDATION.md',
            'BACKLOG.md', 'ARCHITECTURE.md', 'UI_GUIDE.md',
        })
        for name in ['ARCHITECTURE.md', 'UI_GUIDE.md']:
            text = (self.root / name).read_text()
            self.assertIn('Estado: base inicial pendiente', text)
            self.assertIn('Proyecto de prueba', text)
            self.assertNotIn('{{', text)

    def test_existing_specialized_guides_are_not_replaced(self):
        for name in ['ARCHITECTURE.md', 'UI_GUIDE.md']:
            (self.root / name).write_bytes(b'Approved source with manual edits.\r\n')
        before = self.files()
        result = self.run_init()
        self.assertEqual(len(result['written']), 5)
        self.assertTrue(all(self.files()[name] == body for name, body in before.items()))

    def test_specialized_guide_conflict_blocks_all_creation(self):
        (self.root / 'ARCHITECTURE.md').mkdir()
        result = self.run_init()
        self.assertFalse(result['ok'])
        self.assertEqual(result['written'], [])
        self.assertEqual(self.files(), {})

    def test_existing_backlog_history_is_preserved(self):
        body = b'B-040 | completed | evidence\nB-041 | blocked | dependency\n'
        (self.root / 'BACKLOG.md').write_bytes(body)
        self.run_init()
        self.assertEqual((self.root / 'BACKLOG.md').read_bytes(), body)

    def test_empty_existing_file_is_not_treated_as_missing(self):
        (self.root / 'LESSONS.md').write_bytes(b'')
        self.run_init()
        self.assertEqual((self.root / 'LESSONS.md').read_bytes(), b'')

    def test_name_variant_causes_no_writes(self):
        (self.root / 'agents.md').write_text('Custom case-sensitive instructions')
        before = self.files()
        result = self.run_init()
        self.assertFalse(result['ok'])
        self.assertEqual(before, self.files())
        self.assertEqual(result['written'], [])

    def test_symlink_is_not_followed_even_when_dangling(self):
        for dangling in (False, True):
            with self.subTest(dangling=dangling), tempfile.TemporaryDirectory() as outside:
                target = Path(outside) / 'private.md'
                if not dangling:
                    target.write_bytes(b'External content')
                link = self.root / 'AGENTS.md'
                link.symlink_to(target)
                result = self.run_init()
                self.assertFalse(result['ok'])
                self.assertEqual(result['written'], [])
                if not dangling:
                    self.assertEqual(target.read_bytes(), b'External content')
                else:
                    self.assertFalse(target.exists())
                link.unlink()

    def test_directory_collision_causes_no_writes(self):
        (self.root / 'MEMORY.md').mkdir()
        result = self.run_init()
        self.assertFalse(result['ok'])
        self.assertEqual(result['written'], [])
        self.assertEqual(self.files(), {})

    def test_bad_template_causes_no_partial_creation(self):
        with tempfile.TemporaryDirectory() as empty, patch.object(module, 'ASSETS', Path(empty)):
            with self.assertRaises(FileNotFoundError):
                self.run_init()
        self.assertEqual(list(self.root.iterdir()), [])

    def test_concurrent_creator_is_preserved(self):
        actual_open = Path.open
        def racing_open(path, mode='r', *args, **kwargs):
            if path == self.root / 'MEMORY.md' and mode == 'xb':
                with actual_open(path, 'wb') as prior:
                    prior.write(b'Written by another process')
            return actual_open(path, mode, *args, **kwargs)
        with patch.object(Path, 'open', racing_open):
            result = self.run_init()
        self.assertTrue(result['ok'])
        self.assertEqual(result['documents']['MEMORY.md'], 'preserved_concurrent')
        self.assertEqual((self.root / 'MEMORY.md').read_bytes(), b'Written by another process')

    def test_missing_root_is_not_created(self):
        root = self.root / 'missing'
        with self.assertRaises(FileNotFoundError):
            module.initialize(root, None, '2026-10-30', True)
        self.assertFalse(root.exists())

    def test_invalid_date_writes_nothing(self):
        with self.assertRaises(ValueError):
            module.initialize(self.root, None, 'not-a-date', True)
        self.assertEqual(self.files(), {})


if __name__ == '__main__':
    unittest.main(verbosity=2)
