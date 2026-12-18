import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestSharedContractsGate(unittest.TestCase):
    def test_validate_contracts_passes(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            runpy.run_path(str(ROOT / "scripts" / "validate_contracts.py"), run_name="__main__")
        self.assertIn("[CONTRACT-GATE-PASS]", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
