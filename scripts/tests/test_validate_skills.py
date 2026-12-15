"""验证实际仓库元数据与黄金示例执行边界。"""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('validator', Path(__file__).parents[1] / 'validate_skills.py')
v = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(v)


class ValidationTests(unittest.TestCase):
    def test_repository_accepts_existing_license_metadata(self):
        errors, _ = v.check_repository(require_examples=True)
        self.assertFalse([e for e in errors if 'unexpected frontmatter' in e])

    def test_unknown_metadata_and_line_limit_still_fail(self):
        original = v.parse_frontmatter
        def invalid(path):
            metadata, lines = original(path)
            metadata["unknown-field"] = "invalid"
            return metadata, lines + [""] * 501
        with patch.object(v, 'parse_frontmatter', side_effect=invalid):
            errors, _ = v.check_repository(require_examples=True)
        self.assertTrue(any('unknown-field' in e for e in errors))
        self.assertTrue(any('maximum is 500' in e for e in errors))

    def test_missing_lockfile_blocks_structure_gate(self):
        original = Path.is_file
        def missing_lock(path):
            return False if path.name == 'Cargo.lock' else original(path)
        with patch.object(Path, 'is_file', missing_lock):
            errors, _ = v.check_repository(require_examples=True)
        self.assertEqual(sum('Cargo.lock is missing' in e for e in errors), 30)

    def test_fetches_every_example_and_runs_python_binding(self):
        manifests = [v.SKILLS_DIR / 'rust-stable/examples/golden-basic/Cargo.toml',
                     v.SKILLS_DIR / 'rust-uniffi-building/examples/golden-uniffi/Cargo.toml']
        calls = []
        def record(command, cwd, environment):
            calls.append(command)
            return None
        with patch.object(v, 'run_command', side_effect=record):
            errors = v.check_examples(manifests, fetch_dependencies=True)
        self.assertEqual(errors, [])
        self.assertEqual(sum(c[:2] == ['cargo', 'fetch'] for c in calls), 2)
        self.assertTrue(any('generate' in c and 'python' in c for c in calls))
        self.assertTrue(any(c[0] == v.sys.executable and 'assert' in ' '.join(c) for c in calls))
        for c in calls:
            if c[:2] in (['cargo', 'check'], ['cargo', 'test'], ['cargo', 'clippy'], ['cargo', 'build']):
                self.assertIn('--locked', c)
                self.assertIn('--offline', c)

    def test_fetch_failure_blocks_validation(self):
        manifest = v.SKILLS_DIR / 'rust-stable/examples/golden-basic/Cargo.toml'
        with patch.object(v, 'run_command', return_value='fetch failed'):
            self.assertEqual(v.check_examples([manifest], fetch_dependencies=True), ['fetch failed'])


if __name__ == '__main__':
    unittest.main()
