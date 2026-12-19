<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / shared-contracts" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/shared-contracts" />
  <meta itemprop="programmingLanguage" content="Protobuf, OpenAPI 3.1, JSON ABI" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ja.md)
> **Architectural Role (`Task, Algorithms & Code Graph`):** Cross-service gRPC Protobuf schemas, OpenAPI 3.1 REST specifications, and canonical smart contract interface definitions.
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `shared-contracts`

Canonical, versioned **Contract Bridge** for the 39-repository `WORLD-OF-METARANG` ecosystem (`GNU AGPL-3.0`).

## Contents
1. **`proto/` (23 Protobuf files):**
   - `proto/canonical/v1/` (`common.proto`, `auth_bridge.proto`): Resolves `AuthService` and `common.proto` drift between `core-microservices` and `world-3d-server`.
   - `proto/core/` & `proto/world3d/`: Namespace-isolated domain gRPC definitions + `proto/drift-resolution-manifest.json`.
2. **`abis/` (11 Normalized Arbitrum Smart Contract ABIs):**
   - Standardized `<ContractName>.abi.json` envelopes normalized from `blockchain-abi` (fixing legacy `.abi`, `.json.txt`, and `.jason.txt` extensions).
3. **`openapi/` (4 OpenAPI Specifications):**
   - Indexed in `openapi/registry-openapi-3.1.json` covering `core-microservices`, `sso-core`, `admin-panel`, and `shop-3d-api`.
4. **Automated Breaking-Change CI Gate:**
   - `scripts/validate_contracts.py` & `.github/workflows/contract-breaking-gate.yml` block accidental symbol/RPC removals against `schemas/contracts-baseline.lock.json`.
