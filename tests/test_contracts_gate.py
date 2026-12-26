import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import contract_integrity_checks as cic  # noqa: E402
import validate_contracts  # noqa: E402

EXPECTED_ABI_BUNDLE = "19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4"


def _clone_contracts_fixture(dst: Path) -> Path:
    for folder in ("abis", "i18n", "openapi", "proto", "schemas"):
        shutil.copytree(ROOT / folder, dst / folder)
    return dst


class TestSharedContractsGate(unittest.TestCase):
    def test_baseline_passes_compact_abi_23_proto_lock_and_governance_manifests(self):
        self.assertEqual(validate_contracts.validate_all(), [])
        self.assertEqual(validate_contracts.main(), 0)
        abi_idx = json.loads((ROOT / "abis" / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(abi_idx["bundle_sha256"], EXPECTED_ABI_BUNDLE)
        lock = json.loads((ROOT / "schemas" / "contracts-baseline.lock.json").read_text(encoding="utf-8"))
        self.assertEqual(len(lock["protos"]), 23)
        self.assertIn("proto/canonical/v1/common.proto", lock["protos"])
        self.assertIn("proto/canonical/v1/auth_bridge.proto", lock["protos"])
        self.assertEqual(list(ROOT.rglob("*.pyc")), [])
        gi = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("__pycache__/", gi)
        self.assertIn("*.py[cod]", gi)
        self.assertIn("Autonomous Preflight Bootloader", (ROOT / "AGENTS.md").read_text(encoding="utf-8"))
        dna = json.loads((ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        self.assertEqual(dna["dna_schema_version"], "2.1.0")
        for wf in ("metarang-core.yml", "contract-breaking-gate.yml"):
            txt = (ROOT / ".github" / "workflows" / wf).read_text(encoding="utf-8")
            self.assertIn("\npermissions: {}\n", txt)

    def test_rejects_abi_sha256_tamper_bundle_tamper_and_symbol_removal(self):
        with tempfile.TemporaryDirectory() as td:
            fx = _clone_contracts_fixture(Path(td))
            psc_fp = fx / "abis" / "PSCToken.abi.json"
            psc = json.loads(psc_fp.read_text(encoding="utf-8"))
            orig_abi = list(psc["abi"])
            psc["sha256"] = "0" * 64
            psc_fp.write_text(json.dumps(psc), encoding="utf-8")
            self.assertTrue(any("PSCToken" in e for e in validate_contracts.validate_all(str(fx))))

            psc["abi"] = orig_abi
            psc["sha256"] = cic.compact_sha256(orig_abi)
            psc_fp.write_text(json.dumps(psc), encoding="utf-8")
            idx_fp = fx / "abis" / "index.json"
            idx = json.loads(idx_fp.read_text(encoding="utf-8"))
            orig_bundle = idx["bundle_sha256"]
            idx["bundle_sha256"] = "f" * 64
            idx_fp.write_text(json.dumps(idx), encoding="utf-8")
            self.assertTrue(any("bundle_sha256" in e for e in validate_contracts.validate_all(str(fx))))

            idx["bundle_sha256"] = orig_bundle
            idx_fp.write_text(json.dumps(idx), encoding="utf-8")
            psc["abi"] = [e for e in orig_abi if e.get("name") != "release"]
            psc_fp.write_text(json.dumps(psc), encoding="utf-8")
            self.assertTrue(any("BREAKING CHANGE in PSCToken" in e for e in validate_contracts.validate_all(str(fx))))

    def test_rejects_i18n_locale_and_bundle_tamper_and_openapi_malformed(self):
        with tempfile.TemporaryDirectory() as td:
            fx = _clone_contracts_fixture(Path(td))
            man_fp = fx / "i18n" / "locales-manifest.json"
            man = json.loads(man_fp.read_text(encoding="utf-8"))
            orig_man = json.dumps(man)
            man["bundle_sha256"] = "a" * 64
            man_fp.write_text(json.dumps(man), encoding="utf-8")
            self.assertTrue(any("locales-manifest.json:bundle_sha256" in e for e in validate_contracts.validate_all(str(fx))))

            man_fp.write_text(orig_man, encoding="utf-8")
            (fx / "lang").mkdir(parents=True, exist_ok=True)
            (fx / "lang" / "fa.json").write_text('{"1":"tampered"}', encoding="utf-8")
            self.assertTrue(any("lang/fa.json" in e for e in validate_contracts.validate_all(str(fx))))
            (fx / "lang" / "fa.json").unlink()

            oa_fp = fx / "openapi" / "admin-panel" / "content-webhooks.openapi.json"
            oa_fp.write_text(json.dumps({"openapi": "2.0", "info": {}, "paths": {}}), encoding="utf-8")
            self.assertTrue(any("content-webhooks.openapi.json" in e for e in validate_contracts.validate_all(str(fx))))

    def test_rejects_proto_syntax_duplicate_reserved_tag_removed_rpc_and_unlocked_proto(self):
        with tempfile.TemporaryDirectory() as td:
            fx = _clone_contracts_fixture(Path(td))
            ab_fp = fx / "proto" / "canonical" / "v1" / "auth_bridge.proto"
            orig_ab = ab_fp.read_text(encoding="utf-8")

            ab_fp.write_text(orig_ab + "\nbroken_token_without_semicolon\n", encoding="utf-8")
            self.assertTrue(any("auth_bridge.proto" in e for e in validate_contracts.validate_all(str(fx))))

            ab_fp.write_text(orig_ab.replace("string required_scope = 2;", "string required_scope = 1;"), encoding="utf-8")
            self.assertTrue(any("duplicate" in e for e in validate_contracts.validate_all(str(fx))))

            ab_fp.write_text(orig_ab + "\nmessage BadTag { string x = 19005; }\n", encoding="utf-8")
            self.assertTrue(any("19005" in e for e in validate_contracts.validate_all(str(fx))))

            ab_fp.write_text(
                orig_ab.replace("  rpc IntrospectCitizenSession(IntrospectCitizenSessionRequest) returns (IntrospectCitizenSessionResponse);\n", ""),
                encoding="utf-8",
            )
            self.assertTrue(any("IntrospectCitizenSession" in e for e in validate_contracts.validate_all(str(fx))))

            ab_fp.write_text(orig_ab, encoding="utf-8")
            (fx / "proto" / "untracked.proto").write_text('syntax = "proto3";\npackage x;\n', encoding="utf-8")
            self.assertTrue(any("untracked.proto" in e for e in validate_contracts.validate_all(str(fx))))


if __name__ == "__main__":
    unittest.main()
