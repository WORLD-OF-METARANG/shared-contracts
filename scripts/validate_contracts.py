#!/usr/bin/env python3
"""Canonical contract schema, digest, and breaking-change validator for shared-contracts."""
from __future__ import annotations

import glob
import hashlib
import json
import os
import re
import sys

try:
    from scripts import contract_integrity_checks as cic
except ImportError:
    import contract_integrity_checks as cic  # type: ignore[no-redef]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANONICAL_LOCALES = ["fa", "en", "ar", "ru", "zh", "tr", "ja"]
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def read_json(fp: str):
    with open(fp, "r", encoding="utf-8") as fh:
        return json.load(fh)


def read_text(fp: str) -> str:
    with open(fp, "r", encoding="utf-8") as fh:
        return fh.read()


def validate_all(root: str | None = None) -> list[str]:
    base = os.path.abspath(root) if root else ROOT
    errors: list[str] = []
    lock_path = os.path.join(base, "schemas", "contracts-baseline.lock.json")
    lock = read_json(lock_path) if os.path.exists(lock_path) else {"abis": {}, "protos": {}}

    abi_files = sorted(glob.glob(os.path.join(base, "abis", "*.abi.json")))
    if not abi_files:
        errors.append("No normalized *.abi.json files found in abis/")

    seen_abis = {}
    for af in abi_files:
        data = read_json(af)
        for req in ("schema_version", "contractName", "network", "chainId", "sha256", "abi"):
            if req not in data:
                errors.append(f"{af}: missing required field '{req}'")
        abi_list = data.get("abi")
        if not isinstance(abi_list, list):
            errors.append(f"{af}: 'abi' must be a JSON array")
            abi_list = []
        cname = data.get("contractName", "")
        seen_abis[cname] = {
            f"{e.get('type')}:{e.get('name')}"
            for e in abi_list
            if isinstance(e, dict) and e.get("name")
        }

    for base_contract, base_sigs in lock.get("abis", {}).items():
        if base_contract not in seen_abis:
            errors.append(f"BREAKING CHANGE: Contract ABI removed -> {base_contract}")
        elif removed := (set(base_sigs) - seen_abis[base_contract]):
            errors.append(f"BREAKING CHANGE in {base_contract}: removed symbols {sorted(removed)}")

    abi_idx_path = os.path.join(base, "abis", "index.json")
    if not os.path.exists(abi_idx_path):
        errors.append("Missing abis/index.json")
    else:
        abi_idx = read_json(abi_idx_path)
        contracts = abi_idx.get("contracts", [])
        if abi_idx.get("total_contracts") != 11 or len(contracts) != 11:
            errors.append(f"Expected 11 contracts in abis/index.json, got {abi_idx.get('total_contracts')}")
        for item in contracts:
            adata = read_json(os.path.join(base, item["file"]))
            actual_sha = cic.compact_sha256(adata["abi"])
            locked_sha = (lock.get("abi_digests") or {}).get(item["contractName"], actual_sha)
            if item.get("sha256") != actual_sha or adata.get("sha256") != actual_sha or actual_sha != locked_sha:
                errors.append(f"SHA-256 mismatch on {item['contractName']}")
        bundle_in = "|".join(f"{c['contractName']}:{c.get('sha256', '')}" for c in contracts)
        exp_bundle = hashlib.sha256(bundle_in.encode("utf-8")).hexdigest()
        locked_bundle = lock.get("abi_bundle_sha256", exp_bundle)
        if abi_idx.get("bundle_sha256") != exp_bundle or exp_bundle != locked_bundle:
            errors.append("SHA-256 mismatch on abis/index.json:bundle_sha256")

    i18n_man_path = os.path.join(base, "i18n", "locales-manifest.json")
    if not os.path.exists(i18n_man_path):
        errors.append("Missing i18n/locales-manifest.json")
    else:
        i18n_man = read_json(i18n_man_path)
        locales = i18n_man.get("locales", [])
        if [x.get("code") for x in locales] != CANONICAL_LOCALES:
            errors.append("Expected 7 canonical locales in i18n/locales-manifest.json")
        errors.extend(cic.validate_i18n_digests(base, i18n_man, lock))

    errors.extend(cic.validate_openapi_registry(base))
    errors.extend(cic.validate_protos_and_lock(base, lock))
    return errors


def main() -> int:
    errs = validate_all()
    if errs:
        for err in errs:
            print(f"[CONTRACT-GATE-FAIL] {err}", file=sys.stderr)
        return 1
    print("[CONTRACT-GATE-PASS] Verified ABIs, Protobufs, OpenAPI registry & 7-locale manifest with 0 breaking changes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
