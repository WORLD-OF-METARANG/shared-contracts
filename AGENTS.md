# AI Agent Engineering Guide — `WORLD-OF-METARANG/shared-contracts` (`REPO-006`)

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/shared-contracts` (`REPO-006`), AI agents MUST run live preflight discovery:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos shared-contracts`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["shared-contracts"] })`
- **Living Constitution (`v2.9.0`):** [`WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)

This repository is the constitutional contract source of truth (Protobuf v3 schemas, OpenAPI 3.1 registry specifications, Arbitrum One JSON ABIs, and 7-locale i18n manifest) for the **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture; active repositories resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` with zero hardcoded repository counts per `AE-HC-02`). Machine-readable metadata resides in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Science Branch:** `core` / `contract-bridge-specs` (`ci_profile: proto-openapi-abi`)
- **Criticality Tier:** `Tier-0-Constitutional` (`GNU AGPL-3.0-only`)
- **Deployment Plane:** `declarative-schema-or-ci`

## 2. Pre-Merge Atomic Refactor & Contract Integrity Guards
- **Atomic Lock Peers:** `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine`
- **AST-Locked Core Algorithm (`CG-ALGO-01`):** Preserve `main()` in `scripts/validate_contracts.py` (`ALG-MFL-08`) and keep all validators pure Python 3.12 stdlib with dual-entrypoint import safety.
- **Compact ABI & 7-Locale Digest Parity:** Enforce compact JSON SHA-256 serialization (`separators=(",", ":")`) matching `WORLD-OF-METARANG/blockchain-abi` (`bundle_sha256: 19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`), full lock coverage in `schemas/contracts-baseline.lock.json`, strict `LF` (`\n`) line endings, workflow-root `permissions: {}`, 40-char Commit SHA pinning, zero tracked `.pyc` artifacts, DCO sign-off (`git commit -s`), and valid `Task-UID` & `Citizen-ID`.

## 3. Mandatory Verification Commands
- `(unset PYTHONPATH && PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/validate_contracts.py)`
- `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
