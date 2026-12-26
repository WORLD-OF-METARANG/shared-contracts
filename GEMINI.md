# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/shared-contracts` · `REPO-006`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Governance Constitution:** `v2.9.0`  
> **Forensic Vault Reference:** `WORLD-OF-METARANG/audit-engine/catalog/architecture-topology/shared-contracts/FORENSIC_DOSSIER.md`

## 0. Autonomous Preflight Bootloader
Before designing, editing, or opening Pull Requests in `WORLD-OF-METARANG/shared-contracts` (`REPO-006`), AI agents MUST load live governance context:
- **Local CLI Preflight:** `PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos shared-contracts`
- **Edge MCP Tool (`/mcp/dev`):** `metarang_get_live_governance_context({ "repos": ["shared-contracts"] })`
- **Living Constitution (`v2.9.0`):** `WORLD-OF-METARANG/executive-specs/constitution/governance-constitution.json`

## 1. Repository Identity, 4D Taxonomy & Blast Radius
- **Repository:** `WORLD-OF-METARANG/shared-contracts` (`REPO-006`) · License `AGPL-3.0-only`
- **Science Branch / CI Profile:** `contract-bridge-specs` (`proto-openapi-abi`)
- **Execution Plane:** `declarative-schema-or-ci` (`AI-Governance-Specs`)
- **Criticality Tier:** `Tier-0-Constitutional`
- **Active Fleet Resolution:** Active repositories are resolved dynamically from `WORLD-OF-METARANG/task-hub/schema/repo-registry.json` (`0` hardcoded repository counts per `AE-HC-02`).
- **Atomic-Lock Peers:** `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine`.

## 2. Canonical Contract Baselines & Guardrails
- **Arbitrum One ABIs (`abis/index.json` & `abis/*.abi.json`):** `11/11` contracts serialized via compact JSON (`separators=(",", ":")`) with `bundle_sha256: 19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`, matching `WORLD-OF-METARANG/blockchain-abi` (`dist/index.json`) byte-for-byte.
- **Protobuf v3 Lock (`proto/**/*.proto` & `schemas/contracts-baseline.lock.json`):** All `23/23` `.proto` files (including `proto/canonical/v1/{common,auth_bridge}.proto`), gRPC services, RPC signatures, and message field tags are locked and syntax-checked in pure Python 3.12 stdlib (`scripts/contract_integrity_checks.py`).
- **7-Locale i18n Manifest (`i18n/locales-manifest.json`):** `fa`, `en`, `ar`, `ru`, `zh`, `tr`, `ja` (`bundle_sha256: dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9`).
- **OpenAPI 3.1 Registry (`openapi/registry-openapi-3.1.json`):** Validates target standard `3.1.0` and all referenced JSON/YAML specifications without third-party runtime dependencies.
- **AST-Locked Core Algorithm (`CG-ALGO-01`):** `main()` in `scripts/validate_contracts.py` (`ALG-MFL-08`) is invariant-locked.

## 3. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Closes WORLD-OF-METARANG/shared-contracts#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  (unset PYTHONPATH && PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/validate_contracts.py)
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, workflow-root `permissions: {}`, 40-char Commit SHA pinning for third-party GitHub Actions, zero committed `.pyc` bytecode binaries, and zero inline scanner bypasses.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.9.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos shared-contracts --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["shared-contracts"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.9.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`, `GOV-PRIV-13`, `GOV-DATA-14`, `GOV-AUTONOMY-15`, `GOV-BUGFIRST-16`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** None · **Downstream `LOCKSTEP` Consumers:** `blockchain-abi`, `core-microservices`, `executive-specs`, `multiverse-foundation`, `shared-sdk`, `sso-core`, `world-3d-server`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-MFL-08` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `(unset PYTHONPATH && PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/validate_contracts.py)` && `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/`
<!-- METARANG-GOV-GRAPH:END -->
