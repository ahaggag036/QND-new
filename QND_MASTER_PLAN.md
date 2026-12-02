# QND — Master Project Charter & Continuity Record

**Document status:** Working continuity plan; product charter and architecture remain subject to explicit review  
**Plan version:** 0.1  
**Last reviewed:** 2026-12-02  
**Repository:** https://github.com/ahaggag036/QND-new  
**Default branch:** `main`

> This document is the continuity anchor for all future QND work. A new chat or contributor must read it before proposing or implementing changes. It records decisions and verified state separately from proposals. Do not silently replace the architecture or roadmap; update this document through an explicit, dated decision.

---

## 1. Product objective

QND's current working product hypothesis is a governed cognitive-operational environment that helps authorized users complete declared knowledge/work tasks through traceable evidence, recommendations, controlled execution, and review. A personal AI workspace is one possible product expression, not yet a final product/category decision. The recovered CORE-001 charter remains a proposal pending owner review.

QND must not become merely:
- a chat interface,
- a conventional task manager,
- a collection of disconnected screens,
- a thin wrapper around one AI provider.

The intended product loop is:

**Knowledge and context → decisions → plans → tasks → agent/tool execution → recorded results → reusable knowledge.**

The user should be able to manage core information locally, use AI to understand and act on that information, connect external services under controlled permissions, and access the same underlying system from multiple clients over time.

## 2. Non-negotiable architectural principles

1. **One domain foundation:** projects, entities, tasks, notes, files, relationships, events, and activity must have coherent domain models and stable identifiers.
2. **UI is not the business logic:** Android, Web, and Desktop are clients of the same domain capabilities, not separate implementations of the product.
3. **Provider independence:** AI providers and agent frameworks are replaceable adapters. QND's data and core workflows must not depend on one model vendor.
4. **Local-first, sync-capable:** core information must remain useful offline. Synchronization must be designed deliberately, with conflict handling and backups.
5. **Inspectable execution:** agent and automation runs need states, logs, outputs, error handling, cancellation, and resumability where appropriate.
6. **Explicit permissions:** external integrations and consequential actions must use scoped credentials and approval policies.
7. **Portable user data:** provide documented export, backup, and restore paths. Never make a proprietary AI service the only home for user data.
8. **Testable increments:** each release has acceptance criteria and automated tests. A successful APK build is not proof that product workflows work.

## 3. Verified current baseline (as of 2026-12-02)

### Android app

Repository: `ahaggag036/QND-new`

The current Android project is Kotlin + Jetpack Compose. The inspected `MainActivity.kt` currently:
- displays the QND Universe interface,
- creates and deletes entities,
- creates and deletes tasks,
- toggles task completion,
- stores entities and tasks as JSON strings in Android `SharedPreferences`.

The current app is therefore an early UI/local-data prototype, not yet the complete QND Foundation and not yet an AI workspace.

Inspected implementation files:
- `app/src/main/java/com/qnd/universe/MainActivity.kt`
- `app/src/main/AndroidManifest.xml`
- `app/build.gradle.kts`
- `build.gradle.kts`
- `settings.gradle.kts`

The Android build configuration inspected uses Kotlin, Jetpack Compose, Android Gradle Plugin 8.7.3, Kotlin 2.0.21, Java/JVM target 17, compile SDK 35, and min SDK 26.

### CI and APK

A GitHub Actions run was previously verified successful:
- Workflow: `QND Android Build`
- Run ID: `46796213107`
- Result: `completed / success`
- Commit: `995b115b505b46db41cfb5f71d028d2d5e090802`
- Artifact: `QND-Android-debug`
- Artifact size: 15,856,498 bytes
- Artifact SHA-256: `56443f72e2d25e2ff0903808e87a880314665d2dae103e513fd548dd84687b22`
- Run URL: https://github.com/ahaggag036/QND-new/actions/runs/46796213107

The user has reported that they downloaded, installed, and opened the APK. Their observed result is that the app currently behaves as a basic interface. This is a user-reported device test, not an independently reproduced test in this record.

Do not infer that all recent workflow runs succeeded. The run above is the specific verified successful run. Do not claim that a device/emulator test suite has passed unless such a test is actually run.

### Recovered archives and verified evidence

The upload commit `1c0a988e69b77653ed125ecf3566be2ed6736c78` added seven ZIP packages and supporting records. Their integrity and available checksum manifests have now been checked. The complete findings are in [`docs/QND_0.2_ARCHIVE_RECOVERY_ASSESSMENT.md`](docs/QND_0.2_ARCHIVE_RECOVERY_ASSESSMENT.md).

Verified results:
- Seven of seven ZIP archives passed integrity checks.
- `qnd_foundation_prototype_0.1.2.zip`: outer SHA-256 matches its published manifest.
- `QND_OWNER_ACCESS_0.1.3.zip`: 26/26 internal file hashes match.
- `QND_OWNER_ACCESS_0.1.3_AIMLAPI_PATCH.zip`: 32/32 patch-manifest entries match.
- `QND_MASTER_LIBRARY_v1.1_2026-11-26.zip`: 37/37 library-manifest entries match.
- `NQD_UCS_v0.1_bootstrap.zip`: 3/3 payload hashes match.
- `PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip`: 5/5 manifest entries match.
- Source tests were independently rerun: Foundation 0.1.2 = 43 passed; Owner Access 0.1.3 = 61 passed; Owner Access plus AIMLAPI patch = 65 passed. `compileall` passed for all three trees.

### Project identity and legacy boundary

The recovered `QND_MASTER_LIBRARY_v1.1_2026-11-26` and `QND_RESEARCH_REGISTER_v0.1.md` are essential project-history and research inputs. The library explicitly separates the new QND track from legacy QND Foundation 0.1.x and from QCCE. It says legacy code may inform the new project only after independent technical review and a separately recorded decision.

`CORE-001` is marked `RESEARCH / PROPOSAL — REVIEW REQUIRED`; it is not an approved product charter or implementation specification. Its proposed description is a governed cognitive-operational environment. ORG-001's self-organizing intelligence framing remains a research hypothesis, not a requirement that the first release use multi-agent orchestration.

The following packages are separate tracks and must not be merged automatically:
- `NQD_UCS_v0.1_bootstrap.zip` describes NQD-01 / NQD World continuity state, not QND Foundation.
- `QCCE_Companion_Cognitive_Operating_Kit_v0.1.zip` belongs to the assistant-method development track.
- `PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip` is a separate Paoooo gate bootstrap.

### Security status — urgent

`QND-new` is public. The tracked `QND_OWNER_CREDENTIALS_0.1.3.txt` is documented as a plaintext file containing Owner ID, Owner Access Secret, and Owner Recovery Secret. The public Owner Access ZIPs contain `QND_STATE/runtime-signing.key`, `QND_STATE/runtime.sqlite3`, and an unencrypted recovery bundle. Treat the corresponding credentials and signing key as compromised. Do not reuse the preinitialized owner state. Rotate/revoke credentials and keys, and remove sensitive material from public distribution; deleting current files alone does not remove them from Git history.

No credential values, key bytes, SQLite state, or recovery bundle contents were copied into this plan or the safe source-review export.

## 4. Target architecture (proposal only; no technology decision approved)

The target is a layered, modular system:

- **Clients:** Android first; Web and Desktop later.
- **API boundary:** authenticated API for remote clients and services.
- **Foundation Core:** domain rules and use cases for projects, entities, tasks, notes, files, relationships, events, and activity.
- **Persistence:** SQLite for local/single-node foundations; PostgreSQL when server-side multi-user or concurrent deployment requires it. Avoid premature distributed complexity.
- **AI Engine:** provider-neutral model interface, context assembly, memory retrieval, structured outputs, and policy checks.
- **Agent/Tool Runtime:** explicit tool registry, scoped permissions, execution state, logs, cancellation, retries, and approvals.
- **Automation Engine:** triggers, schedules, conditions, workflow runs, and observable outcomes.
- **Integration Layer:** external services and MCP-compatible tools through isolated adapters.
- **Knowledge Layer:** document ingestion, extraction, indexing, full-text search, and later semantic retrieval.
- **Operations:** configuration, secrets management, backups, migrations, monitoring, and CI.

Candidate technologies discussed: Kotlin/Jetpack Compose for Android; Python/FastAPI for a potential backend; SQLite initially; PostgreSQL for server scale; MCP for compatible tool integrations. These are architectural candidates, not completed implementation decisions. Select dependencies only after inspecting the existing Foundation packages and validating deployment needs.

## 5. Product capability map

1. **QND Foundation:** canonical data model, persistence, relationships, migrations, API, search, activity history, backup/restore.
2. **QND Intelligence:** conversational assistant, context retrieval, long-term project memory, model-provider abstraction, structured intent/action planning.
3. **QND Agents:** specialized tool-using agents, orchestration, execution traces, approvals, error recovery.
4. **QND Automation:** event triggers, schedules, conditional workflows, retries, run history.
5. **QND Connect:** Gmail, Calendar, Drive, GitHub, other services, and MCP-compatible integrations.
6. **QND Knowledge:** document library, extraction, indexing, source-grounded retrieval, knowledge graph.
7. **QND Everywhere:** Android, Web, Desktop, offline operation, synchronization, notifications.

These are target capabilities, not claims about current functionality.

## 6. Proposed working roadmap (pending charter and use-case review)

### QND 0.2 — Charter, requirements, and foundation decision (next milestone)

Purpose: convert the recovered conceptual/research record into an owner-reviewed, testable product boundary before selecting or copying implementation technology.

Work:
- review CORE-001 and the open decisions in QND Master Library v1.1;
- select the first concrete use cases, primary user, deployment boundary, data classes, and maximum authority level;
- keep proposal, recommendation, decision, authorization, and execution distinct;
- define requirements and traceable acceptance tests, including CH-01..CH-12;
- establish a simple baseline and independent evaluation protocol;
- compare the Android prototype and legacy 0.1.x runtime against those requirements without assuming either is the new core;
- write ADRs for domain model, persistence, API, execution boundary, and clients only after requirements are stable;
- address public-repository secret exposure before using any Owner Access state.

Acceptance criteria:
- CORE-001 is explicitly accepted, revised, or rejected by the project owner;
- first use cases and non-goals are documented;
- requirements trace to acceptance tests;
- baseline test outcomes and evaluation thresholds are recorded before implementation;
- legacy reuse decisions are component-specific and documented;
- security remediation is recorded and no credentials or signing keys remain in public source control.

### QND 0.3 — Unified foundation and projects

Projects, entities, tasks, notes, files, relationships, tags, priorities, due dates, activity history, search, and stable APIs. Android must use the same domain rules as any future client.

### QND 0.4 — AI workspace and memory

In-app conversation; provider-neutral model adapter; context retrieval from QND data; project-scoped memory; structured plans and proposed actions; review before writing consequential changes.

### QND 0.5 — Agents and execution

Tool registry; scoped permissions; agent orchestration; observable runs; logs, errors, cancellation, and approval gates. First prove one end-to-end agent workflow before multiplying agent types.

### QND 0.6 — Integrations and automation

Prioritized connectors (initial candidates: Gmail, Google Calendar, Drive, GitHub); MCP-compatible integration boundary; triggers, schedules, conditions, workflow history, retries, and approval policies.

### QND 0.7 — Knowledge system

Document ingestion; text extraction; metadata; full-text search; source-grounded retrieval; later semantic indexing and knowledge graph.

### QND 1.0 — Multi-client product

Web/Desktop clients; synchronization; offline conflict strategy; backup/restore; operational monitoring; security and performance hardening.

Version numbers are milestones, not calendar promises. Do not start later milestones by bypassing unmet acceptance criteria in earlier ones.

## 7. Immediate execution order

1. **Archive recovery and integrity:** completed for the seven ZIP packages; see the archive assessment and CI run.
2. **Legacy code verification:** completed initial reruns (43/43, 61/61, 65/65) on the safe source export; this verifies local prototype tests, not production deployment.
3. **Security remediation:** treat the public Owner Access secrets/state as compromised; rotate/revoke and remove sensitive artifacts from public distribution with history cleanup.
4. **Project-boundary review:** use QND Master Library v1.1 and QND_RESEARCH_REGISTER_v0.1; preserve the explicit separation of QND, legacy Foundation, NQD-UCS, QCCE, and PAOOOO.
5. **Charter and use-case review:** accept/revise CORE-001, select initial use cases/non-goals, authority level, users, data classes, and deployment boundary.
6. **Requirements and evaluation:** define testable requirements and CH-01..CH-12; run a baseline before choosing implementation architecture.
7. **Architecture and implementation:** only then select storage/API/runtime and implement small, tested increments. No direct reuse of legacy code without a component-level decision.

Do not begin with decorative UI expansion, a large collection of mock screens, or premature agent orchestration. Build the data and execution foundation first.

## 8. Decision and change control

- This document is the canonical project plan until explicitly superseded.
- A new chat must read this file and inspect current repository state before continuing.
- Separate every report into **verified**, **proposed**, and **unknown**.
- Do not report a feature as implemented merely because it appears in this roadmap.
- Do not silently change milestone scope, architecture boundaries, data ownership, or technology choices.
- When a decision changes, add a dated entry to the decision log and update affected roadmap sections.
- Every implementation task should state: objective, files/modules affected, migration impact, tests, acceptance criteria, and resulting commit/run IDs.
- At the end of each work session, update the status section below with completed work, evidence, blockers, and the exact next action.

## 9. Current status and handover

**Current milestone:** QND 0.2 — archive recovery and legacy source verification completed; charter/use-case review is the active gate.  
**Current product state:** early Android prototype plus recovered research/history library; no approved new-QND runtime architecture yet.  
**Current verified evidence:** seven archives pass ZIP integrity; checksum manifests pass where present; legacy source tests rerun at 43/43, 61/61, and 65/65.  
**Current project artifact:** [`docs/QND_0.2_CHARTER_AND_USE_CASE_GATE.md`](docs/QND_0.2_CHARTER_AND_USE_CASE_GATE.md) records a proposed UC-01, first-slice boundaries, and a candidate authority model; none are owner-approved.  
**Current next action:** recover the authoritative CH-01..CH-12 definitions from the Master Library v1.1 archive and map them verbatim to the working requirements draft; obtain owner decisions on CORE-001, UC-01, authority boundaries, and baseline thresholds before selecting architecture.
**New working artifact:** [`docs/QND_0.2_REQUIREMENTS_TRACEABILITY_DRAFT.md`](docs/QND_0.2_REQUIREMENTS_TRACEABILITY_DRAFT.md) contains QREQ-001..QREQ-012 and six proposed UC-01 acceptance scenarios. It does not replace CH-01..CH-12.

### Session handover template

Update this section at the end of every substantial work session:

- Date:
- Current branch and commit:
- Milestone:
- Changes actually made:
- Tests/builds actually run and their exact outcomes:
- Artifacts and checksums:
- Decisions made (with rationale):
- Open issues/blockers:
- Exact next action:

### Decision log

- **2026-12-02:** This continuity plan was created as a working proposal, not an approved product charter. The recovered QND Master Library v1.1 establishes that legacy Foundation 0.1.x is separate from the new QND track and may be reused only after independent review and an explicit decision.
- **2026-12-02:** Seven uploaded archives and their available manifests were checked; legacy test suites were rerun. Findings are recorded in `docs/QND_0.2_ARCHIVE_RECOVERY_ASSESSMENT.md`.
- **2026-12-02:** Public Owner Access secrets and signing/state artifacts are treated as compromised. Security remediation is a prerequisite to using that preinitialized owner state.
- **2026-12-02:** The charter/use-case gate brief was added in commit `3b7765e6e5fc4f718890f4b9a0607e0fe5a02296`. A speculative Room implementation was kept separate and PR #3 was closed unmerged because architecture selection must follow owner review, requirements, and baseline evaluation.
- **2026-12-02:** The closed Room experiment's GitHub Actions test run failed during compilation of a repository unit test (`kotlinx.coroutines.flow.first` unresolved); the APK build was skipped. This experiment is not part of the main branch and is not an accepted implementation. No successful QND 0.2 Android build is claimed.

- **2026-12-02:** Added a draft QND 0.2 requirements traceability matrix and six UC-01 acceptance scenarios on branch `qnd-0.2/requirements-traceability`. The draft distinguishes source commitments from UC-01 derivations, leaves scoring thresholds unset pending owner approval, and explicitly marks recovery of authoritative CH-01..CH-12 definitions as blocking. No implementation architecture was selected.

# Session handover — 2026-12-02 (continuation)

- Repository state was re-read from GitHub before continuing.
- PR #2 is open as Draft, head `qnd-0.2/archive-audit`, base `main`, head SHA `d82cbf5ee93da840cf0ef352109bf5cd0fe30781`. Its check-run `inspect` completed with conclusion `success`.
- PR #4 is open as Draft, head `qnd-0.2/requirements-traceability`, base `qnd-0.2/archive-audit`, head SHA `40d883963a5290cae31ede5a99a3289ac963c493`, and GitHub reports it mergeable. Its `Gitar` check-run completed with conclusion `success`. PR #4 changes exactly the master plan, charter/use-case gate, and requirements traceability draft.
- The authoritative archive `QND_MASTER_LIBRARY_v1.1_2026-11-26.zip` is present at the repository root on `qnd-0.2/archive-audit` (144,872 bytes). The earlier archive audit records ZIP integrity and 37/37 manifest entries passing. In this continuation, repository metadata and the assessment were inspected, but the binary archive itself was not extracted; therefore CH-01..CH-12 verbatim definitions remain unrecovered in the current working documents.
- The assessment confirms CORE-001 is marked `RESEARCH / PROPOSAL — REVIEW REQUIRED`; do not treat it as approved. The candidate UC-01, A0–A3 authority vocabulary, first-slice exclusions, and numerical baseline thresholds also remain owner decisions.
- No code, build, APK, runtime test, or architecture decision was produced in this continuation.

**Next exact action:** obtain an extractable copy of the Master Library archive in a runtime that can read ZIP binaries; extract and locate the authoritative CORE-001 and CH-01..CH-12 source passages; preserve each definition verbatim with path/section provenance; then create the CH-to-QREQ/scenario mapping and update this plan. Do not substitute inferred test names or paraphrases for the authoritative definitions.
