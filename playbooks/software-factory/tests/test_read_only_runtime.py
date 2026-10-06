"""Standalone checker entry points must not mutate their installed script directory."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class ReadOnlyRuntimeTests(unittest.TestCase):
    def test_cli_imports_leave_no_bytecode_even_when_install_is_writable(self):
        with tempfile.TemporaryDirectory(prefix='playbook-cli-install-') as directory:
            installed = Path(directory) / 'scripts'
            shutil.copytree(SCRIPTS, installed, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            before = {path.relative_to(installed): path.read_bytes() for path in installed.rglob('*') if path.is_file()}
            environment = {key: value for key, value in os.environ.items()
                           if key not in ('PYTHONDONTWRITEBYTECODE', 'PYTHONPYCACHEPREFIX')}
            # Deliberately omit -B: shell fallbacks have the same read-only guarantee.
            for name in ('check-implementation-plans.py', 'check-doc-status.py', 'doc-approval.py',
                         'factory-status.py', 'review-ledger.py', 'collect-agent-runs.py',
                         'run-check.py', 'request-developer.py', 'check-default-branch.py'):
                with self.subTest(script=name):
                    result = subprocess.run([sys.executable, str(installed / name), '--help'],
                                            cwd=directory, env=environment, capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn('usage:', result.stdout.lower())
                    self.assertFalse((installed / '__pycache__').exists(), name)
            after = {path.relative_to(installed): path.read_bytes() for path in installed.rglob('*') if path.is_file()}
            self.assertEqual(before, after)


if __name__ == '__main__':
    unittest.main()
