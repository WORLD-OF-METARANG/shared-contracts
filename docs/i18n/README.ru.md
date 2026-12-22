<!-- METARANG-7LANG-HEADER-START -->
<div itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / shared-contracts" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/shared-contracts" />
  <meta itemprop="programmingLanguage" content="Protocol Buffers (proto3), Solidity JSON ABI, OpenAPI 3.1 (YAML/JSON), JSON Schema, Python 3.12" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />
</div>

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![40-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/docs/i18n/README.ja.md)
> **Архитектурная роль (`architecture-topology` · `REPO-006`):** Конституционный единый источник многопротокольных контрактов: 23 Protobuf (`metarang.canonical.v1`), 11 ABI Arbitrum One, 4 спецификации OpenAPI 3.1, манифест 7 локалей i18n и шлюз совместимости.
<!-- METARANG-7LANG-HEADER-END -->

# Метавселенная Метаранг / `shared-contracts` (`REPO-006`)

Репозиторий **`WORLD-OF-METARANG/shared-contracts`** (`REPO-006`, лицензия `AGPL-3.0-only`) — конституционный реестр контрактов уровня `Tier-0-Constitutional`, определяющий все межрепозиторные бинарные, HTTP, Web3 и i18n-интерфейсы **Метавселенной Метаранг**: **23 файла `.proto`** (`2` канонических `metarang.canonical.v1` + `14` `core-microservices` + `7` `world-3d-server`), **11 нормализованных ABI Arbitrum One (`chainId: 42161`)** (`abis/index.json` `v1.1.0`), **4 спецификации OpenAPI 3.1** и **манифест 7 локалей i18n** (`1,819` ключей на локаль), контролируемые `scripts/validate_contracts.py` и `contract-breaking-gate.yml` в связке с **Единым входом «Туннель времени» (SSO)**, **Четырьмя обязательными шлюзами `ci-actions@v2`** и **Реестром опыта XP и международного резюме**.

---

## 1. Архитектурная роль и 4D-таксономия управления

Все показатели ниже верифицированы напрямую по базовому коммиту `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9` (`origin/main`) и снимку `code-graph/snapshots/repos/shared-contracts.symbols.json`.

| Измерение управления | Верифицированное значение (Ground-Truth) | Источник доказательств |
| :--- | :--- | :--- |
| **ID и слаг репозитория** | `REPO-006` · `WORLD-OF-METARANG/shared-contracts` | `audit-engine/catalog/index-40-repos.json` |
| **Измерение 1 — Научная ветвь** | `architecture-topology` | `catalog/index-40-repos.json` |
| **Измерение 2 — Плоскость исполнения** | `AI-Governance-Specs` (`declarative-schema-or-ci`) | `catalog/index-40-repos.json` |
| **Измерение 3 — Уровень критичности** | `Tier-0-Constitutional` | `catalog/index-40-repos.json` |
| **Измерение 4 — Версия аудита и готовность** | `AUDIT-v2026.12.19-R3` · **`74%`** | `audit-engine` |
| **Базовый SHA коммита (`main`)** | `9ad017ad5bd355cf2bd1a8ac3ece3e097fa1e0b9` | `git rev-parse origin/main` |
| **Лицензия и владение** | `AGPL-3.0-only` · `@hosseinqadiri` (`HM-2000001`) | `LICENSE`, `.github/CODEOWNERS` |
| **Объём кодовой базы** | **57** files (`2` `.pyc`) · **4671** src/wf LOC (`4690` total code LOC) | AST scan (`origin/main`) |
| **Набор автотестов** | **1** file(s) (`19` LOC, **1** tests) | `PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` |
| **Проиндексированные AST / контрактные символы** | **63** symbols / services / workflows / schemas | `code-graph/snapshots/repos/shared-contracts.symbols.json` |
| **Связанные узлы атомарной блокировки** | `shared-sdk`, `blockchain-abi`, `core-microservices`, `world-3d-server`, `sso-core`, `i18n-engine` | `repo-topology/topology/edges.json` |

---

## 2. Межрепозиторная архитектура и потоки выполнения

Диаграммы `mermaid` ниже отражают фактические зависимости времени выполнения, контракты и контуры управления из `origin/main` и `repo-topology/topology/edges.json`.

### 2.1 Топология зависимостей и радиус поражения (Flowchart)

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

### 2.2 Сквозная последовательность выполнения (Sequence Diagram)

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

## 3. Анатомия кодовой базы и полная таблица экспортируемых символов

Каждый производственный модуль, workflow YAML, сервис Protobuf и JSON Schema из `origin/main` (`9ad017ad5bd3`) проиндексирован ниже и зеркалирован в `code-graph/snapshots/repos/shared-contracts.symbols.json`.

| Путь к файлу | Строк (LOC) | Тип | Экспортируемые символы / сервисы / схемы |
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

### 3.1 Полный справочник проиндексированных символов (`63`)

| Имя символа | Тип | Файл и строка | Сигнатура / описание |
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

## 4. Матрица верификации контрактов, схем и ABI

Сверка межрепозиторных контрактов, выполненная на этапе `stage2-arch` (`AUDIT-v2026.12.19-R3`), включая хэши SHA-256, инварианты схем и исполняемый фрагмент проверки.

| Свойство контракта / инвариант | Верифицированное значение |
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

### 4.1 Канонический фрагмент верификации и интеграции

```bash
# Run breaking-change & SHA-256 contract gate (zero .pyc output)
PYTHONDONTWRITEBYTECODE=1 python3 scripts/validate_contracts.py

# Run unittest suite
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v

# Cross-verify 3-way ABI parity against shared-sdk & blockchain-abi
python3 -c "import json; idx=json.load(open('abis/index.json')); print('shared-contracts ABIs:', idx['total_contracts'], 'bundle:', idx['bundle_sha256'][:16])"
```

---

## 5. Точные команды установки, синхронизации, сборки и тестирования

Запускайте эти локальные команды перед коммитом или открытием Pull Request. Все файлы обязаны использовать переводы строк `LF` и не оставлять неотслеживаемых `.pyc`.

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

## 6. Матрица переменных окружения и конфигурации среды

Никогда не коммитьте `.env`, приватные ключи или секреты вебхуков. Настраивайте секреты исключительно через `wrangler secret put` или GitHub Actions Secrets.

| Переменная / привязка | Область | Обязательно | Назначение и ограничение безопасности |
| :--- | :--- | :---: | :--- |
| `PYTHONDONTWRITEBYTECODE` | Local / CI Python runtime | Recommended | Set to `1` to prevent generating `__pycache__/*.pyc` binaries (see finding `SEC-SC-04`). |
| `GEMINI_API_KEY` | GitHub Actions Secret | Yes | Passed to `ai-spec-gate` and `security-gate` (fix single-brace bug `${ secrets.GEMINI_API_KEY }` in `metarang-core.yml:55`). |

---

## 7. Четыре обязательных шлюза `ci-actions@v2` и активные находки аудита

Каждый Pull Request проходит четыре обязательных шлюза `WORLD-OF-METARANG/ci-actions@v2` (`governance`, `auto-ci`, `security-gate`, `ai-spec-gate`), обеспечивающих DCO (`git commit -s`), Conventional Commits, `Citizen-ID`, фиксацию Actions по 40-символьному SHA, LF, SHA-256 и полный запрет встроенных исключений сканеров.

| Слой шлюза | Вызываемый workflow | Область контроля |
| :--- | :--- | :--- |
| **Слой 1 — Управление (Governance)** | `reusable-pr-governance.yml@v2` | Проверка заголовка Conventional Commit, `Citizen-ID` (`HM-*`), подписи DCO (`Signed-off-by`), `Task-UID` и связанной подзадачи `task-hub`. |
| **Слой 2 — Авто-CI (Auto-CI)** | `reusable-auto-ci.yml@v2` | Определение стека (Python / Node.js / Go / Solidity / JSON / YAML), запуск модульных тестов и валидация JSON/схем. |
| **Слой 3 — Шлюз безопасности (Security Gate)** | `reusable-security-gate.yml@v2` | Поиск секретов Gitleaks, SAST Semgrep (обязательный SHA-256, ноль встроенных подавлений), сканер Trivy и AI Redteam. |
| **Слой 4 — Жёсткий AI-шлюз спецификаций** | `reusable-ai-spec-gate.yml@v2` | Архитектурный аудит Gemini по критериям приёмки подзадачи с последовательной очередью (`needs: [governance, security-gate]`). |

### 7.1 Подтверждённые находки безопасности, дрейфа и CI (`AUDIT-v2026.12.19-R3`)

| ID находки | Критичность | Расположение | Криминалистическое наблюдение |
| :--- | :---: | :--- | :--- |
| **SEC-SC-01** | **CRITICAL** | `.github/workflows/metarang-core.yml:34, 55` | `security-gate` uses malformed single-brace `GEMINI_API_KEY: ${ secrets.GEMINI_API_KEY }` instead of `${{ secrets.GEMINI_API_KEY }}`, silently passing a literal string to AI Redteam; `ai-spec-gate` also omits `security-gate` from `needs:`. |
| **SEC-SC-02** | **HIGH** | `abis/index.json, scripts/validate_contracts.py:72, shared-sdk/src/contracts/abis.ts & blockchain-abi/scripts/build-abi-registry.mjs:46` | 3-Way ABI Drift Reconciled: (1) `shared-sdk/src/contracts/abis.ts` exports 11 `const` symbols total (2 chain IDs + 1 aggregate map + only **8** ABIs), omitting `CitizenLevelsPele`, `LevelAssets1155` (48 entries), and `LevelRewardNFTLegacy` (41 entries) present in `shared-contracts/abis/index.json` (11 contracts). (2) All 11 ABI arrays are semantically identical between `shared-contracts` and `blockchain-abi`, yet **all 11 SHA-256 digests & `bundle_sha256` diverge** (`cf221a919611fdd4...` vs `19082e2373813c11...`) because Python `json.dumps()` inserts spaces while Node `JSON.stringify()` is compact. |
| **SEC-SC-03** | **HIGH** | `scripts/validate_contracts.py:45-83 & schemas/contracts-baseline.lock.json` | `validate_contracts.py` never verifies `abis/index.json:bundle_sha256`, never validates `i18n/locales-manifest.json:bundle_sha256` or per-locale SHA-256s, performs zero OpenAPI 3.1 or `protoc`/`buf` syntax validation, and `contracts-baseline.lock.json` only locks 21/23 `.proto` files (omitting `proto/canonical/v1/{common,auth_bridge}.proto`). |
| **SEC-SC-04** | **MEDIUM** | `scripts/__pycache__/validate_contracts.cpython-314.pyc & tests/__pycache__/test_contracts_gate.cpython-314.pyc` | 2 compiled Python 3.14 `.pyc` bytecode binaries are committed to `origin/main` because `.gitignore` is completely absent. |
| **SEC-SC-05** | **MEDIUM** | `Root governance manifests & tests/test_contracts_gate.py` | `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json` are absent on `origin/main`, and `tests/test_contracts_gate.py` (19 LOC, 1 test) has zero negative tests for breaking ABI/gRPC removals or SHA-256 tampering. |

---

## 8. Процесс Issue-First в `task-hub`, начисление XP и пять хранилищ управления

Прямые коммиты в `main` запрещены. Любое инженерное изменение начинается с утверждённой задачи в `WORLD-OF-METARANG/task-hub`, привязывается к подзадаче репозитория до push ветки и после слияния автоматически начисляет XP в **Реестр опыта XP и международного резюме**.

1. Создайте или проверьте подзадачу репозитория, назначьте исполнителя и свяжите её с родительским эпиком `WORLD-OF-METARANG/task-hub` через GitHub Sub-Issues API **до** push любой ветки.
2. Внесите изменения в тематической ветке (`feat/...` или `fix/...`), прогоните локальные тесты без генерации `.pyc` и убедитесь в наличии только LF.
3. Подпишите каждый коммит `git commit -s` (DCO) в формате Conventional Commits с указанием `(TASK-UID)`, а в описании PR укажите `Task-UID`, `Citizen-ID` и `Closes WORLD-OF-METARANG/shared-contracts#<issue>`.
4. Пройдите все 4 шлюза `ci-actions@v2` (`0 fail`, `0 pending`), чтобы верифицированный XP (`S_final = S_task × Q_exec`) автоматически зафиксировался в **Реестре опыта XP и международного резюме**.

### 8.1 Приоритетная дорожная карта развития в `task-hub`

| Приоритет | Предлагаемый Task-UID | Родительский эпик | Результат и критерии приёмки | Ожидаемый эффект |
| :---: | :--- | :--- | :--- | :--- |
| **P0** | `MR-SC-01-FIX-SECRET-EXPR-AND-ABI-CANON` | `MR-INFRA-07-CONTRACTS` | Fix `${{ secrets.GEMINI_API_KEY }}` + `needs: [governance, security-gate]` in `metarang-core.yml`, standardize ABI hashing to compact `json.dumps(abi, separators=(',', ':'))` matching `blockchain-abi` (`19082e2373813c11...`), and verify `bundle_sha256`. | Eliminates cross-repo SHA-256 divergence and restores CI security gate. |
| **P0** | `MR-SC-02-SDK-11-ABI-PARITY` | `EP-02-SDK` | Update `shared-sdk/scripts/sync-contracts.mjs` to auto-generate all 11 ABI exports (`CitizenLevelsPeleAbi`, `LevelAssets1155Abi`, `LevelRewardNFTLegacyAbi` + existing 8) in `shared-sdk/src/contracts/abis.ts` directly from `shared-contracts/abis/*.abi.json`. | Closes the 11-vs-8 contract ABI export drift across Web3 frontends. |
| **P1** | `MR-SC-03-LOCK-CANONICAL-V1-PROTOS` | `MR-ENTRY-01-PROTO` | Add `proto/canonical/v1/common.proto` and `proto/canonical/v1/auth_bridge.proto` (`CanonicalAuthBridgeService`) to `schemas/contracts-baseline.lock.json` and integrate `buf lint` + `buf breaking` in `contract-breaking-gate.yml`. | Protects canonical cross-service auth bridge against wire-breaking edits. |
| **P1** | `MR-SC-04-CLEAN-PYC-AND-GITIGNORE` | `MR-INFRA-08-AUDIT` | Add `.gitignore`, purge both committed `.pyc` files from `main`, and add `AGENTS.md`, `GEMINI.md`, and `metarang.dna.json`. | Eliminates binary pollution and raises audit readiness from 74% to 95%+. |
| **P2** | `MR-SC-05-OPENAPI-NEGATIVE-TESTS` | `EP-02-CONTRACTS` | Add OpenAPI 3.1 JSON/YAML validation, `i18n/locales-manifest.json` SHA-256 verification, and >= 12 negative-path unit tests in `tests/test_contracts_gate.py`. | Guarantees deterministic contract integrity across all 4 protocol planes. |

### 8.2 Синхронизированный архив пяти хранилищ управления

| Хранилище управления | Репозиторий и ветка | Путь к синхронизированному артефакту |
| :--- | :--- | :--- |
| **Vault 1 — `audit-engine`** | `feat/forensic-catalog-stages` (`PR #10`) | `catalog/architecture-topology/shared-contracts/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **Vault 2 — `code-graph`** | `feat/mr-readme-00-intel-mesh` (`PR #8`) | `snapshots/repos/shared-contracts.symbols.json` |
| **Vault 3 — `repo-topology`** | `feat/mr-readme-00-intel-mesh` (`PR #7`) | `topology/agents-guides/shared-contracts.GEMINI.md` |
| **Vault 4 — `executive-specs`** | `feat/mr-readme-00-intel-mesh` (`PR #4`) | `architecture/dossiers/architecture-topology/shared-contracts-charter.md` |
| **Vault 5 — `metarang-media`** | `feat/mr-readme-00-intel-mesh` (`PR #109`) | `geo-dossiers/shared-contracts.md` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Живой граф управления, межрепозиторной топологии и Master Sheet

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Каноническая роль и слой:** `shared-contracts` · `core` / `contract-bridge-specs` (`ci_profile: proto-openapi-abi`) — Cross-repo Protobuf, OpenAPI 3.1, Arbitrum ABIs & i18n manifest source of truth | مرجع واحد قراردادهای Protobuf، OpenAPI 3.1، ABI و مانیفست زبان متارنگ
- **Маршрут доставки GOV-STAGE-11:** Стандартный защищённый `PR -> main` (`dokploy_stage_enabled: false`)
- **Репозитории плоскости управления:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Живая Конституция `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Поставщики вверх по потоку (Upstream):** Нет (независимый узел)
- **Потребители вниз по потоку (`LOCKSTEP`):** [`blockchain-abi`](https://github.com/WORLD-OF-METARANG/blockchain-abi) · [`core-microservices`](https://github.com/WORLD-OF-METARANG/core-microservices) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`multiverse-foundation`](https://github.com/WORLD-OF-METARANG/multiverse-foundation) · [`shared-sdk`](https://github.com/WORLD-OF-METARANG/shared-sdk) · [`sso-core`](https://github.com/WORLD-OF-METARANG/sso-core) · [`world-3d-server`](https://github.com/WORLD-OF-METARANG/world-3d-server)
- **Каталогизированные алгоритмы ядра (`GOV-ALGO-10`):** [`ALG-MFL-08`](https://github.com/WORLD-OF-METARANG/shared-contracts/blob/main/scripts/validate_contracts.py#L100-L107) (main) · [Центральный реестр](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Единая таблица Master Google Sheet (10 вкладок, публичные ссылки):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
