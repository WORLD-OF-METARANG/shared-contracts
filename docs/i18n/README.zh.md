<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / shared-contracts" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/shared-contracts" />
  <meta itemprop="programmingLanguage" content="Protocol Buffers (proto3), Solidity JSON ABI, OpenAPI 3.1 (YAML/JSON), JSON Schema, Python 3.12" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7):** [English](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ja.md)
> **架构职责 (`architecture-topology` · `REPO-006`):** 多协议契约宪政单一事实来源：23 份 Protobuf（含 `metarang.canonical.v1`）、11 份 Arbitrum One ABI、4 份 OpenAPI 3.1 规范、7 语种 i18n 清单及破坏性变更门禁。
<!-- METARANG-7LANG-HEADER-END -->

# Metarang 国际开源元宇宙 / `shared-contracts` (`REPO-006`)

**`WORLD-OF-METARANG/shared-contracts`** (`REPO-006`，`AGPL-3.0-only`) 是 **Metarang 国际开源元宇宙** 的 `Tier-0-Constitutional` 级跨仓库契约注册表，统一治理全部二进制、HTTP、Web3 与国际化接口：包含 **23 份 `.proto` 定义**（`2` 份 `metarang.canonical.v1` 规范桥接契约 + `14` 份 `core-microservices` + `7` 份 `world-3d-server`）、**11 份 Arbitrum One (`chainId: 42161`) 标准化 Solidity ABI**（`abis/index.json` `v1.1.0`）、**4 份 OpenAPI 3.1 规范**（`core-microservices`、`sso-core`、`admin-panel`、`shop-3d-api`）以及 **7 语种 i18n 清单**（每语种 `1,819` 个键），由 `scripts/validate_contracts.py` 与 `contract-breaking-gate.yml` 强制守卫，并与 **时间隧道统一身份认证 (Time-Tunnel SSO)**、**`ci-actions@v2` 四重零妥协质量门禁** 及 **XP 贡献积分账本与国际工程履历** 全面对接。

---

## 1. 架构职责与 4D 治理分类体系

以下全部指标均直接基于基线提交 `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9` (`origin/main`) 与 `code-graph/snapshots/repos/shared-contracts.symbols.json` 实测验证。

| 治理维度 | 源码实测基线值 (Ground-Truth) | 证据来源 |
| :--- | :--- | :--- |
| **仓库 ID 与标识** | `REPO-006` · `WORLD-OF-METARANG/shared-contracts` | `audit-engine/catalog/index-40-repos.json` |
| **维度 1 — 科学分支** | `architecture-topology` | `catalog/index-40-repos.json` |
| **维度 2 — 执行平面** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **维度 3 — 关键等级** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **维度 4 — 审计版本与就绪度** | `AUDIT-v2026.12.19-R3` · **`74%`** | `audit-engine` |
| **基线提交 SHA (`main`)** | `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9` | `git rev-parse origin/main` |
| **许可证与代码所有者** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **代码库规模** | **57** files (`2` `.pyc`) · **4671** src/wf LOC (`4690` total code LOC) | AST scan (`origin/main`) |
| **自动化测试套件** | **1** file(s) (`19` LOC, **1** tests) | `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` |
| **已索引 AST / 契约符号数** | **63** symbols / services / workflows / schemas | `code-graph/snapshots/repos/shared-contracts.symbols.json` |
| **原子锁联动对等仓库** | `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine` | `repo-topology/topology/edges.json` |

---

## 2. 跨仓库架构拓扑与端到端执行流

以下 `mermaid` 图表完整映射基于 `origin/main` 真实源码与 `repo-topology/topology/edges.json` 验证的运行、契约与治理依赖。

### 2.1 跨仓库拓扑与爆炸半径流程图 (Flowchart)

```mermaid
flowchart LR
    subgraph Upstream["Authoritative Producers"]
        BA["blockchain-abi\n(11 Raw ABIs -> dist/index.json)"]
        I18N["i18n-engine\n(7 Locales · 1,819 Keys)"]
        CORE["core-microservices\n(14 Protos + OpenAPI)"]
        W3D["world-3d-server\n(7 Protos)"]
        SSO["sso-core, admin-panel,\nshop-3d-api (3 OpenAPI Specs)"]
    end

    subgraph Contracts["shared-contracts (Tier-0 · REPO-006)"]
        ABIS["abis/*.abi.json + index.json (11)"]
        PROTOS["proto/canonical/v1/* (2)\nproto/core/* (14) · proto/world3d/* (7)"]
        OA["openapi/registry-openapi-3.1.json (4)"]
        LOC["i18n/locales-manifest.json (7)"]
        GATE["scripts/validate_contracts.py\n+ contracts-baseline.lock.json"]
    end

    subgraph Downstream["Downstream Consumers"]
        SDK["shared-sdk\n(8/11 ABIs — 3 Missing Drift!)"]
        APPS["web-nextjs · app-reactjs · sso-web"]
    end

    BA --> ABIS --> GATE
    I18N --> LOC --> GATE
    CORE --> PROTOS --> GATE
    W3D --> PROTOS
    CORE --> OA --> GATE
    SSO --> OA
    ABIS -.->|"sync-contracts.mjs"| SDK --> APPS
    LOC --> SDK
```

### 2.2 端到端运行时序图 (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant Prod as Producer Repo (blockchain-abi / core / i18n)
    participant SC as shared-contracts PR
    participant Gate as contract-breaking-gate.yml (validate_contracts.py)
    participant Lock as schemas/contracts-baseline.lock.json
    participant SDK as shared-sdk (sync-contracts.mjs)

    Prod->>SC: Propose updated ABI, .proto, OpenAPI 3.1, or i18n manifest
    SC->>Gate: Execute python3 scripts/validate_contracts.py
    Gate->>Lock: Assert zero removed ABI symbols & zero removed gRPC services
    Gate->>SC: Verify 11 ABIs SHA-256, >=20 protos, OpenAPI registry & 7 locales
    Gate-->>SC: [CONTRACT-GATE-PASS] (0 breaking changes)
    SC->>SDK: Downstream sync-contracts.mjs regenerates TypeScript bindings
```

---

## 3. 代码库解剖与完整导出符号清单

`origin/main` (`9ad017ad5bd3`) 上的全部生产模块、工作流 YAML、Protobuf 服务与 JSON Schema 均已索引于下表并同步至 `code-graph/snapshots/repos/shared-contracts.symbols.json`。

| 文件路径 | 代码行数 (LOC) | 类型 | 导出符号 / 服务 / Schema |
| :--- | :---: | :--- | :--- |
| `.github/workflows/contract-breaking-gate.yml` | 21 | `workflow` | `Contract Schema & Breaking-Change Gate` |
| `.github/workflows/metarang-core.yml` | 58 | `workflow` | `MetaRang Unified Governance & CI` |
| `proto/canonical/v1/auth_bridge.proto` | 35 | `protobuf` | `CanonicalAuthBridgeService` |
| `proto/canonical/v1/common.proto` | 22 | `protobuf` | — |
| `proto/core/auth.proto` | 997 | `protobuf` | `AuthService`, `UserService`, `ProfileLimitationService`, `KYCService`, `CitizenService`, `PersonalInfoService`, `ProfilePhotoService`, `SettingsService`, `UserEventsService`, `WalletConnectionService`, … (+1) |
| `proto/core/calendar.proto` | 93 | `protobuf` | `CalendarService` |
| `proto/core/commercial.proto` | 269 | `protobuf` | `WalletService`, `TransactionService`, `ReferralService`, `UserVariableService`, `WalletHistoryService` |
| `proto/core/commercial_rates.proto` | 19 | `protobuf` | `AssetRateService` |
| `proto/core/common.proto` | 62 | `protobuf` | — |
| `proto/core/dynasty.proto` | 287 | `protobuf` | `DynastyService`, `JoinRequestService`, `FamilyService`, `DynastyPrizeService` |
| `proto/core/features.proto` | 917 | `protobuf` | `FeatureService`, `FeatureMarketplaceService`, `FeatureProfitService`, `BuildingService`, `MapsService`, `CitizenFeaturesService`, `CitizenBuildingsService`, `IsicCodeService` |
| `proto/core/financial.proto` | 98 | `protobuf` | `OrderService`, `StoreService` |
| `proto/core/levels.proto` | 324 | `protobuf` | `LevelService`, `ActivityService` |
| `proto/core/notifications.proto` | 115 | `protobuf` | `NotificationService`, `SMSService`, `EmailService` |
| `proto/core/social.proto` | 151 | `protobuf` | `FollowService`, `ChallengeService` |
| `proto/core/storage.proto` | 138 | `protobuf` | `FileStorageService`, `ImageService` |
| `proto/core/support.proto` | 297 | `protobuf` | `TicketService`, `ReportService`, `UserEventReportService`, `NoteService` |
| `proto/core/training.proto` | 273 | `protobuf` | `VideoService`, `CategoryService`, `CommentService`, `ReplyService` |
| `proto/world3d/protos/auth/auth.proto` | 114 | `protobuf` | `AuthService` |
| `proto/world3d/protos/common/common.proto` | 32 | `protobuf` | — |
| `proto/world3d/protos/common/user.proto` | 30 | `protobuf` | — |
| `proto/world3d/protos/health.proto` | 35 | `protobuf` | `HealthService` |
| `proto/world3d/protos/realtime/realtime.proto` | 17 | `protobuf` | `RealtimeService` |
| `proto/world3d/protos/realtime/realtime_stream.proto` | 24 | `protobuf` | `RealtimeStreamService` |
| `proto/world3d/src/voice/npc/voiceNpcPublisher.proto` | 65 | `protobuf` | `VoiceNpcPublisher` |
| `schemas/abi-envelope.schema.json` | 30 | `json_schema` | `MetaRang Normalized ABI Envelope v1.0.0` |
| `schemas/i18n-locales.schema.json` | 37 | `json_schema` | `WORLD-OF-METARANG Canonical 7-Language Manifest Schema` |
| `scripts/validate_contracts.py` | 111 | `python` | `read_json`, `read_text`, `validate_all`, `main` |

### 3.1 完整索引符号参考（共 `63` 项）

| 符号名称 | 类型 | 源文件与行号 | 签名 / 说明 |
| :--- | :--- | :--- | :--- |
| `.github/workflows/contract-breaking-gate.yml` | `workflow` | `.github/workflows/contract-breaking-gate.yml:1` | `Contract Schema & Breaking-Change Gate` |
| `.github/workflows/metarang-core.yml` | `workflow` | `.github/workflows/metarang-core.yml:1` | `MetaRang Unified Governance & CI` |
| `CanonicalAuthBridgeService` | `grpc_service` | `proto/canonical/v1/auth_bridge.proto:10` | `—` |
| `AuthService` | `grpc_service` | `proto/core/auth.proto:11` | `—` |
| `UserService` | `grpc_service` | `proto/core/auth.proto:27` | `—` |
| `ProfileLimitationService` | `grpc_service` | `proto/core/auth.proto:40` | `—` |
| `KYCService` | `grpc_service` | `proto/core/auth.proto:47` | `—` |
| `CitizenService` | `grpc_service` | `proto/core/auth.proto:58` | `—` |
| `PersonalInfoService` | `grpc_service` | `proto/core/auth.proto:68` | `—` |
| `ProfilePhotoService` | `grpc_service` | `proto/core/auth.proto:74` | `—` |
| `SettingsService` | `grpc_service` | `proto/core/auth.proto:82` | `—` |
| `UserEventsService` | `grpc_service` | `proto/core/auth.proto:92` | `—` |
| `WalletConnectionService` | `grpc_service` | `proto/core/auth.proto:896` | `—` |
| `SearchService` | `grpc_service` | `proto/core/auth.proto:956` | `—` |
| `CalendarService` | `grpc_service` | `proto/core/calendar.proto:10` | `—` |
| `WalletService` | `grpc_service` | `proto/core/commercial.proto:11` | `—` |
| `TransactionService` | `grpc_service` | `proto/core/commercial.proto:22` | `—` |
| `ReferralService` | `grpc_service` | `proto/core/commercial.proto:29` | `—` |
| `UserVariableService` | `grpc_service` | `proto/core/commercial.proto:34` | `—` |
| `WalletHistoryService` | `grpc_service` | `proto/core/commercial.proto:222` | `—` |
| `AssetRateService` | `grpc_service` | `proto/core/commercial_rates.proto:8` | `—` |
| `DynastyService` | `grpc_service` | `proto/core/dynasty.proto:10` | `—` |
| `JoinRequestService` | `grpc_service` | `proto/core/dynasty.proto:18` | `—` |
| `FamilyService` | `grpc_service` | `proto/core/dynasty.proto:31` | `—` |
| `DynastyPrizeService` | `grpc_service` | `proto/core/dynasty.proto:38` | `—` |
| `FeatureService` | `grpc_service` | `proto/core/features.proto:11` | `—` |
| `FeatureMarketplaceService` | `grpc_service` | `proto/core/features.proto:30` | `—` |
| `FeatureProfitService` | `grpc_service` | `proto/core/features.proto:406` | `—` |
| `BuildingService` | `grpc_service` | `proto/core/features.proto:414` | `—` |
| `MapsService` | `grpc_service` | `proto/core/features.proto:689` | `—` |
| `CitizenFeaturesService` | `grpc_service` | `proto/core/features.proto:746` | `—` |
| `CitizenBuildingsService` | `grpc_service` | `proto/core/features.proto:835` | `—` |
| `IsicCodeService` | `grpc_service` | `proto/core/features.proto:895` | `—` |
| `OrderService` | `grpc_service` | `proto/core/financial.proto:11` | `—` |
| `StoreService` | `grpc_service` | `proto/core/financial.proto:17` | `—` |
| `LevelService` | `grpc_service` | `proto/core/levels.proto:8` | `—` |
| `ActivityService` | `grpc_service` | `proto/core/levels.proto:22` | `—` |
| `NotificationService` | `grpc_service` | `proto/core/notifications.proto:10` | `—` |
| `SMSService` | `grpc_service` | `proto/core/notifications.proto:19` | `—` |
| `EmailService` | `grpc_service` | `proto/core/notifications.proto:25` | `—` |
| `FollowService` | `grpc_service` | `proto/core/social.proto:10` | `—` |
| `ChallengeService` | `grpc_service` | `proto/core/social.proto:19` | `—` |
| `FileStorageService` | `grpc_service` | `proto/core/storage.proto:10` | `—` |
| `ImageService` | `grpc_service` | `proto/core/storage.proto:19` | `—` |
| `TicketService` | `grpc_service` | `proto/core/support.proto:10` | `—` |
| `ReportService` | `grpc_service` | `proto/core/support.proto:20` | `—` |
| `UserEventReportService` | `grpc_service` | `proto/core/support.proto:27` | `—` |
| `NoteService` | `grpc_service` | `proto/core/support.proto:37` | `—` |
| `VideoService` | `grpc_service` | `proto/core/training.proto:10` | `—` |
| `CategoryService` | `grpc_service` | `proto/core/training.proto:20` | `—` |
| `CommentService` | `grpc_service` | `proto/core/training.proto:28` | `—` |
| `ReplyService` | `grpc_service` | `proto/core/training.proto:38` | `—` |
| `AuthService` | `grpc_service` | `proto/world3d/protos/auth/auth.proto:8` | `—` |
| `HealthService` | `grpc_service` | `proto/world3d/protos/health.proto:9` | `—` |
| `RealtimeService` | `grpc_service` | `proto/world3d/protos/realtime/realtime.proto:14` | `—` |
| `RealtimeStreamService` | `grpc_service` | `proto/world3d/protos/realtime/realtime_stream.proto:9` | `—` |
| `VoiceNpcPublisher` | `grpc_service` | `proto/world3d/src/voice/npc/voiceNpcPublisher.proto:4` | `—` |
| `MetaRang Normalized ABI Envelope v1.0.0` | `json_schema` | `schemas/abi-envelope.schema.json:1` | `—` |
| `WORLD-OF-METARANG Canonical 7-Language Manifest Schema` | `json_schema` | `schemas/i18n-locales.schema.json:1` | `—` |
| `read_json` | `function` | `scripts/validate_contracts.py:12` | `(fp)` |
| `read_text` | `function` | `scripts/validate_contracts.py:17` | `(fp)` |
| `validate_all` | `function` | `scripts/validate_contracts.py:22` | `()` |
| `main` | `function` | `scripts/validate_contracts.py:100` | `()` |

---

## 4. 契约、Schema、ABI 验证矩阵与集成示例

在 `stage2-arch` (`AUDIT-v2026.12.19-R3`) 阶段完成的跨仓库契约核验，涵盖权威 SHA-256 摘要、Schema 不变量及可执行验证脚本。

| 已验证契约属性 / 不变量 | 源码实测值 |
| :--- | :--- |
| `abi_index_version` | `1.1.0` |
| `abi_chain_id` | `42161` |
| `shared_contracts_abi_count` | `11` |
| `blockchain_abi_dist_count` | `11` |
| `shared_sdk_total_const_exports` | `11` |
| `shared_sdk_contract_abi_count` | `8` |
| `shared_sdk_missing_3_abis` | `["CitizenLevelsPele (1 entry)", "LevelAssets1155 (48 entries)", "LevelRewardNFTLegacy (41 entries)"]` |
| `abi_semantic_parity_sc_vs_ba` | `11/11 semantically identical JSON arrays` |
| `abi_sha256_canonicalization_drift` | `shared-contracts bundle_sha256=cf221a919611fdd4... (Python json.dumps default spaces) vs blockchain-abi bundle_sha256=19082e2373813c11... (Node JSON.stringify compact)` |
| `proto_total_files` | `23` |
| `proto_locked_files` | `21` |
| `proto_unlocked_canonical_v1` | `["proto/canonical/v1/common.proto", "proto/canonical/v1/auth_bridge.proto"]` |
| `proto_duplicate_service_resolved` | `AuthService duplicated across proto/core/auth.proto (59 RPCs) and proto/world3d/protos/auth/auth.proto (8 RPCs); unified via metarang.canonical.v1.CanonicalAuthBridgeService` |
| `openapi_specs_count` | `4` |
| `i18n_locales` | `["fa", "en", "ar", "ru", "zh", "tr", "ja"]` |
| `i18n_keys_per_locale` | `1819` |
| `i18n_bundle_sha256` | `dce100d2e74e3609a89bb7e4de4b044de8bc044cde9c78950c698ea9f91b06f9` |

### 4.1 标准验证与集成命令片段

```bash
# Run breaking-change & SHA-256 contract gate (zero .pyc output)
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py

# Run unittest suite
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# Cross-verify 3-way ABI parity against shared-sdk & blockchain-abi
python3 -c "import json; idx=json.load(open('abis/index.json')); print('shared-contracts ABIs:', idx['total_contracts'], 'bundle:', idx['bundle_sha256'][:16])"
```

---

## 5. 精确安装、同步、构建与测试命令

提交代码或发起 Pull Request 前请在本地完整执行以下命令；所有修改必须严格使用 `LF` 换行符且不得残留 `.pyc` 字节码文件。

```bash
# 1. Clone repository
git clone https://github.com/WORLD-OF-METARANG/shared-contracts.git
cd shared-contracts

# 2. Verify Python >= 3.11 (stdlib only; no external pip dependencies required)
python3 --version

# 3. Execute breaking-change validator & unit test gate
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

---

## 6. 环境变量与运行时配置矩阵

严禁提交 `.env`、私钥或 Webhook 密钥；所有敏感凭证必须仅通过 `wrangler secret put` 或 GitHub Actions Secrets 注入。

| 变量 / 绑定名 | 作用域 | 必填 | 用途与安全约束 |
| :--- | :--- | :---: | :--- |
| `PYTHONDONTWRITEBYTECODE` | Local / CI Python runtime | Recommended | Set to `1` to prevent generating `__pycache__/*.pyc` binaries (see finding `SEC-SC-04`). |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |

---

## 7. `ci-actions@v2` 四重零妥协质量门禁与活跃审计发现

所有 Pull Request 均受 `WORLD-OF-METARANG/ci-actions@v2` 四重强制门禁（`governance`、`auto-ci`、`security-gate`、`ai-spec-gate`）约束，强制执行 DCO (`git commit -s`)、Conventional Commits、`Citizen-ID`、40 位 Commit SHA 锁定、LF 换行、SHA-256 摘要及零内联安全豁免。

| 门禁层级 | 可复用工作流 | 强制检查范围 |
| :--- | :--- | :--- |
| **第 1 层 — 治理门禁 (Governance)** | `reusable-pr-governance.yml@v2` | 校验 Conventional Commit 标题、`Citizen-ID` (`HM-*`)、DCO `Signed-off-by`、`Task-UID` 及 `task-hub` 关联子议题。 |
| **第 2 层 — 自动 CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | 自动识别技术栈（Python / Node.js / Go / Solidity / JSON / YAML），运行单元测试与 JSON/Schema 零错校验。 |
| **第 3 层 — 安全门禁 (Security Gate)** | `reusable-security-gate.yml@v2` | Gitleaks 密钥扫描、Semgrep SAST（强制 SHA-256 且禁止内联豁免）、Trivy 依赖扫描与 AI Redteam 审查。 |
| **第 4 层 — AI 规范硬门禁** | `reusable-ai-spec-gate.yml@v2` | 基于子议题验收标准的 Gemini 架构合规审计，采用串行队列（`needs: [governance, security-gate]`）。 |

### 7.1 已证实的安全、契约漂移与 CI 审计发现 (`AUDIT-v2026.12.19-R3`)

| 发现编号 | 严重级别 | 源码位置 | 取证观察 |
| :--- | :---: | :--- | :--- |
| **SEC-SC-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` uses malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently passing a literal string to AI Redteam; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-SC-02** | **HIGH** | `abis/index.json, scripts/validate_contracts.py:72, shared-sdk/src/contracts/abis.ts & blockchain-abi/scripts/build-abi-registry.mjs:46` | 3-Way ABI Drift Reconciled: (1) `shared-sdk/src/contracts/abis.ts` exports 11 `const` symbols total (2 chain IDs + 1 aggregate map + only **8** ABIs), omitting `CitizenLevelsPele`, `LevelAssets1155` (48 entries), and `LevelRewardNFTLegacy` (41 entries) present in `shared-contracts/abis/index.json` (11 contracts). (2) All 11 ABI arrays are semantically identical between `shared-contracts` and `blockchain-abi`, yet **all 11 SHA-256 digests & `bundle_sha256` diverge** (`cf221a919611fdd4...` vs `19082e2373813c11...`) because Python `json.dumps()` inserts spaces while Node `JSON.stringify()` is compact. |
| **SEC-SC-03** | **HIGH** | `scripts/validate_contracts.py:45-83 & schemas/contracts-baseline.lock.json` | `validate_contracts.py` never verifies `abis/index.json:bundle_sha256`, never validates `i18n/locales-manifest.json:bundle_sha256` or per-locale SHA-256s, performs zero OpenAPI 3.1 or `protoc`/`buf` syntax validation, and `contracts-baseline.lock.json` only locks 21/23 `.proto` files (omitting `proto/canonical/v1/{common,auth_bridge}.proto`). |
| **SEC-SC-04** | **MEDIUM** | `scripts/__pycache__/validate_contracts.cpython-314.pyc & tests/__pycache__/test_contracts_gate.cpython-314.pyc` | 2 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is completely absent. |
| **SEC-SC-05** | **MEDIUM** | `Root governance manifests & tests/test_contracts_gate.py` | `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are absent on `origin/main`, and `tests/test_contracts_gate.py` (19 LOC, 1 test) has zero negative tests for breaking ABI/gRPC removals or SHA-256 tampering. |

---

## 8. `task-hub` 议题优先流程、XP 归属与五大治理金库

严禁直接向 `main` 推送提交。每次工程变更均须源于 `WORLD-OF-METARANG/task-hub` 批准的任务，在推送分支前完成子议题关联，并在合并后将认证 XP 自动结算至 **XP 贡献积分账本与国际工程履历**。

1. 在推送任何分支**之前**，创建或核验本仓库子议题、指派负责人，并通过 GitHub Sub-Issues API 将其链接到 `WORLD-OF-METARANG/task-hub` 父级 Epic。
2. 在功能分支（`feat/...` 或 `fix/...`）完成实现，在不生成 `.pyc` 的前提下运行本地测试并校验全部文件为纯 LF 换行。
3. 使用 `git commit -s` (DCO) 与包含 `(TASK-UID)` 的 Conventional Commit 规范提交，并在 PR 正文中声明 `Task-UID`、`Citizen-ID` 与 `Closes WORLD-OF-METARANG/shared-contracts#<issue>`。
4. 通过全部 4 项 `ci-actions@v2` 门禁（`0 fail`、`0 pending`），使认证积分（`S_final = S_task × Q_exec`）自动结算进 **XP 贡献积分账本与国际工程履历**。

### 8.1 `task-hub` 优先级演进路线图

| 优先级 | 建议 Task-UID | 父级 Epic | 交付物与验收标准 | 目标影响 |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SC-01-FIX-SECRET-EXPR-AND-ABI-CANON` | `MR-INFRA-07-CONTRACTS` | Fix `${{ secrets.GEMINI_API_KEY }}` + `needs: [governance, security-gate]` in `metarang-core.yml`, standardize ABI hashing to compact `json.dumps(abi, separators=(',', ':'))` matching `blockchain-abi` (`19082e2373813c11...`), and verify `bundle_sha256`. | Eliminates cross-repo SHA-256 divergence and restores CI security gate. |
| **P0** | `MR-SC-02-SDK-11-ABI-PARITY` | `EP-02-SDK` | Update `shared-sdk/scripts/sync-contracts.mjs` to auto-generate all 11 ABI exports (`CitizenLevelsPeleAbi`, `LevelAssets1155Abi`, `LevelRewardNFTLegacyAbi` + existing 8) in `shared-sdk/src/contracts/abis.ts` directly from `shared-contracts/abis/*.abi.json`. | Closes the 11-vs-8 contract ABI export drift across Web3 frontends. |
| **P1** | `MR-SC-03-LOCK-CANONICAL-V1-PROTOS` | `MR-ENTRY-01-PROTO` | Add `proto/canonical/v1/common.proto` and `proto/canonical/v1/auth_bridge.proto` (`CanonicalAuthBridgeService`) to `schemas/contracts-baseline.lock.json` and integrate `buf lint` + `buf breaking` in `contract-breaking-gate.yml`. | Protects canonical cross-service auth bridge against wire-breaking edits. |
| **P1** | `MR-SC-04-CLEAN-PYC-AND-GITIGNORE` | `MR-INFRA-08-AUDIT` | Add `.gitignore`, purge both committed `.pyc` files from `main`, and add `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json`. | Eliminates binary pollution and raises audit readiness from 74% to 95%+. |
| **P2** | `MR-SC-05-OPENAPI-NEGATIVE-TESTS` | `EP-02-CONTRACTS` | Add OpenAPI 3.1 JSON/YAML validation, `i18n/locales-manifest.json` SHA-256 verification, and >= 12 negative-path unit tests in `tests/test_contracts_gate.py`. | Guarantees deterministic contract integrity across all 4 protocol planes. |

### 8.2 五大治理金库同步归档清单

| 治理金库 | 仓库与分支 | 同步归档路径 |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/shared-contracts/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/shared-contracts.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/shared-contracts.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/shared-contracts-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/shared-contracts.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `shared-contracts` · `core` / `contract-bridge-specs` (`ci_profile: proto-openapi-abi`) — Cross-repo Protobuf, OpenAPI 3.1, Arbitrum ABIs & i18n manifest source of truth | مرجع واحد قراردادهای Protobuf، OpenAPI 3.1، ABI و مانیفست زبان متارنگ
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** 无（独立节点或控制平面）
- **下游消费方（`LOCKSTEP` 协同节点）:** [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`shared-sdk`](https://github.com/WORLD-OF-METARANG/shared-sdk) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-MFL-08`](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/scripts/validate_contracts.py#L100-L107) (main) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
