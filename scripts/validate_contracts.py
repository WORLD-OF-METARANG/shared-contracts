#!/usr/bin/env python3
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

# 1. Validate normalized ABI envelopes & check against baseline removals
lock_path = os.path.join(ROOT, "schemas", "contracts-baseline.lock.json")
lock = json.load(open(lock_path, encoding="utf-8")) if os.path.exists(lock_path) else {"abis": {}, "protos": {}}

abi_files = sorted(glob.glob(os.path.join(ROOT, "abis", "*.abi.json")))
if not abi_files:
    errors.append("No normalized *.abi.json files found in abis/")

seen_abis = {}
for af in abi_files:
    data = json.load(open(af, encoding="utf-8"))
    for req in ("schema_version", "contractName", "network", "chainId", "abi"):
        if req not in data:
            errors.append(f"{af}: missing required field '{req}'")
    if not isinstance(data.get("abi"), list):
        errors.append(f"{af}: 'abi' must be a JSON array")
    cname = data.get("contractName", "")
    sigs = {f"{e.get('type')}:{e.get('name')}" for e in data.get("abi", []) if isinstance(e, dict) and e.get("name")}
    seen_abis[cname] = sigs

for base_contract, base_sigs in lock.get("abis", {}).items():
    if base_contract not in seen_abis:
        errors.append(f"BREAKING CHANGE: Contract ABI removed -> {base_contract}")
    else:
        removed = set(base_sigs) - seen_abis[base_contract]
        if removed:
            errors.append(f"BREAKING CHANGE in {base_contract}: removed symbols {sorted(list(removed))}")

# 2. Validate Protobuf syntax & baseline services
proto_files = sorted(glob.glob(os.path.join(ROOT, "proto", "**", "*.proto"), recursive=True))
if len(proto_files) < 20:
    errors.append(f"Expected >=20 proto files, found {len(proto_files)}")

for pf in proto_files:
    txt = open(pf, encoding="utf-8").read()
    if "syntax" not in txt:
        errors.append(f"{pf}: missing syntax declaration")
    rel = os.path.relpath(pf, ROOT).replace("\\", "/")
    if rel in lock.get("protos", {}):
        svcs = set(re.findall(r"^\s*service\s+([A-Za-z0-9_]+)\s*\{", txt, re.MULTILINE))
        missing_svcs = set(lock["protos"][rel]) - svcs
        if missing_svcs:
            errors.append(f"BREAKING CHANGE in {rel}: removed gRPC services {sorted(list(missing_svcs))}")

# 3. Validate OpenAPI index
oa_reg = os.path.join(ROOT, "openapi", "registry-openapi-3.1.json")
if not os.path.exists(oa_reg):
    errors.append("Missing openapi/registry-openapi-3.1.json")

if errors:
    for err in errors:
        print(f"[CONTRACT-GATE-FAIL] {err}", file=sys.stderr)
    sys.exit(1)

print(f"[CONTRACT-GATE-PASS] Verified {len(abi_files)} ABIs, {len(proto_files)} Protobufs, and OpenAPI registry with 0 breaking changes.")
