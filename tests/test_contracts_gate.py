import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TestSharedContractsGate(unittest.TestCase):
    def test_validate_contracts_passes(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_contracts.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr or res.stdout)
        self.assertIn("[CONTRACT-GATE-PASS]", res.stdout)

if __name__ == "__main__":
    unittest.main()
