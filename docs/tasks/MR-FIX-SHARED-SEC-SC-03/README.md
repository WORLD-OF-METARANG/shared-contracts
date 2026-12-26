# Task Handoff — `MR-FIX-SHARED-SEC-SC-03`, `MR-FIX-SHARED-SEC-SC-04`, `MR-FIX-SHARED-SEC-SC-05`, `MR-FIX-SHARED-SEC-SC-02`

## English Technical Architecture & Deliverables
- **`SEC-SC-03` (`shared-contracts#10` · `MR-FIX-SHARED-SEC-SC-03`)**:
  - Locked all `23/23` `.proto` schemas (adding `proto/canonical/v1/common.proto` and `proto/canonical/v1/auth_bridge.proto`), RPC methods, message field tags, compact ABI digests, and 7-locale digests in `schemas/contracts-baseline.lock.json`.
  - Added pure Python 3.12 stdlib validator `scripts/contract_integrity_checks.py` (with dual-entrypoint import guard in `scripts/validate_contracts.py` preserving AST-locked `ALG-MFL-08` `main()`) verifying `abis/index.json:bundle_sha256`, `i18n/locales-manifest.json:bundle_sha256` & per-locale SHA-256s, OpenAPI `3.1` registry & spec structures, and Proto3 syntax, local imports, duplicate/reserved (`19000..19999`) field tags, and breaking RPC/field removals.
- **`SEC-SC-04` (`shared-contracts#12` · `MR-FIX-SHARED-SEC-SC-04`)**:
  - Removed tracked Python 3.14 `.pyc` binaries (`scripts/__pycache__/validate_contracts.cpython-314.pyc` and `tests/__pycache__/test_contracts_gate.cpython-314.pyc`), added root `.gitignore`, and configured `[build-system]` + `[tool.setuptools]` in `pyproject.toml`.
- **`SEC-SC-05` (`shared-contracts#11` · `MR-FIX-SHARED-SEC-SC-05`)**:
  - Added root `AGENTS.md` (Section 0 Bootloader) and `metarang.dna.json` (`2.1.0`), upgraded `GEMINI.md` (`v2.9.0`), enforced workflow-root default-deny `permissions: {}` across `.github/workflows/{metarang-core.yml,contract-breaking-gate.yml}` with `GEMINI_API_KEY_POOL`, and expanded `tests/test_contracts_gate.py` with isolated negative tamper regression tests.
- **`SEC-SC-02` (`shared-contracts#9` · `MR-FIX-SHARED-SEC-SC-02`) & Polyrepo Boundary**:
  - Reconciled all `11/11` per-contract ABI SHA-256 digests and `bundle_sha256` (`19082e2373813c11d122093a71fabe70abaa42b3132d20bf883d9d459b62dbd4`) to compact JSON serialization (`separators=(",", ":")`), matching `WORLD-OF-METARANG/blockchain-abi` (`scripts/build-abi-registry.mjs:46` / `dist/index.json`) byte-for-byte with zero ABI entry removals.
  - Downstream TypeScript export expansion for the 3 omitted ABIs (`CitizenLevelsPele`, `LevelAssets1155`, `LevelRewardNFTLegacy`) and `ABI_BUNDLE_SHA256` refresh in `WORLD-OF-METARANG/shared-sdk` (`src/contracts/abis.ts` & `src/i18n/locales.ts:19`) are governed in separate polyrepo `shared-sdk` issues (`MR-FIX-SHARED-SEC-SDK-01`, `MR-SDK-02-ABI-CODEGEN`).

## معماری فنی و دستاوردهای تحویلی (فارسی)
- **`SEC-SC-03` (`#10`)**: قفل کامل `23/23` فایل `.proto` (شامل `proto/canonical/v1/{common,auth_bridge}.proto`)، متدهای RPC و تگ فیلدها در `schemas/contracts-baseline.lock.json` و افزودن اعتبارسنج استاندارد پایتون `scripts/contract_integrity_checks.py` با حفظ اثر انگشت AST تابع `main()` (`ALG-MFL-08`).
- **`SEC-SC-04` (`#12`)**: حذف فایل‌های بایت‌کد `.pyc` ردیابی‌شده از گیت، افزودن `.gitignore` ریشه و ایمن‌سازی `pyproject.toml`.
- **`SEC-SC-05` (`#11`)**: افزودن `AGENTS.md` و `metarang.dna.json` نسخه `2.1.0`، به‌روزرسانی `GEMINI.md` به `v2.9.0`، اعمال `permissions: {}` در سطح ریشه ورک‌فلوها و توسعه تست‌های منفی دستکاری در `tests/test_contracts_gate.py`.
- **`SEC-SC-02` (`#9`)**: یکسان‌سازی کامل `11/11` هش SHA-256 قراردادهای ABI و `bundle_sha256` (`19082e2373813c11...`) با سریال‌سازی فشرده JSON منطبق با `WORLD-OF-METARANG/blockchain-abi`؛ همگام‌سازی خروجی‌های TypeScript در مخزن جداگانه `WORLD-OF-METARANG/shared-sdk` ردیابی می‌شود.

## Local Verification Commands
```bash
(unset PYTHONPATH && PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/validate_contracts.py)
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. pytest -v tests/
```
