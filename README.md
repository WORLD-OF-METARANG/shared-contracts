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
