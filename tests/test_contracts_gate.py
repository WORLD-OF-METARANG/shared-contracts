import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import validate_contracts  # noqa: E402


class TestSharedContractsGate(unittest.TestCase):
    def test_validate_contracts_passes(self):
        self.assertEqual(validate_contracts.validate_all(), [])
        self.assertEqual(validate_contracts.main(), 0)


if __name__ == "__main__":
    unittest.main()
