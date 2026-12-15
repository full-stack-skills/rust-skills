"""用真实 Clippy 检查采用的策略是否有效，不依赖文案匹配。"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'skills/rust-style-clippy/assets'


class ContextualLintTests(unittest.TestCase):
    def test_policy_rejects_risks_and_accepts_result_and_test_assertions(self):
        with tempfile.TemporaryDirectory(prefix='rust-lint-policy-') as tmp:
            root = Path(tmp)
            (root / 'src').mkdir()
            (root / 'Cargo.toml').write_text(
                '[package]\nname="policy-probe"\nversion="0.0.0"\nedition="2024"\n'
                + (ASSETS / 'contextual-lints.toml').read_text())
            (root / 'clippy.toml').write_text((ASSETS / 'clippy.toml').read_text())
            environment = os.environ.copy()
            environment['CARGO_TARGET_DIR'] = str(root / 'target')
            def check(source):
                (root / 'src/lib.rs').write_text(source)
                return subprocess.run(
                    ['cargo', 'clippy', '--offline', '--all-targets', '--message-format=json', '--', '-D', 'warnings'],
                    cwd=root, env=environment, text=True, capture_output=True)
            bad = check('''pub fn parse(s: &str) -> u32 { s.parse().unwrap() }
pub fn debug_value(n: u32) -> u32 { dbg!(n) }
pub fn pending() { todo!() }
pub fn dereference(p: &u32) -> u32 { unsafe { *(p as *const u32) } }
''')
            self.assertNotEqual(bad.returncode, 0)
            codes = {message.get('message', {}).get('code', {}).get('code')
                     for line in bad.stdout.splitlines()
                     if (message := json.loads(line)).get('reason') == 'compiler-message'
                     and message.get('message', {}).get('code')}
            self.assertTrue({'clippy::unwrap_used', 'clippy::dbg_macro', 'clippy::todo',
                             'clippy::undocumented_unsafe_blocks'} <= codes, codes)
            good = check('''pub fn parse(s: &str) -> Result<u32, std::num::ParseIntError> { s.parse() }
#[cfg(test)]
mod tests {
    #[test]
    fn parses() { assert_eq!(super::parse("7").unwrap(), 7); }
}
''')
            self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
