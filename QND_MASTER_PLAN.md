# QND — Master Project Charter & Continuity Record

**Document status:** Authoritative working baseline  
**Plan version:** 0.1  
**Last reviewed:** 2026-12-02  
**Repository:** https://github.com/ahaggag036/QND-new  
**Default branch:** `main`

> This document is the continuity anchor for all future QND work. A new chat or contributor must read it before proposing or implementing changes. It records decisions and verified state separately from proposals. Do not silently replace the architecture or roadmap; update this document through an explicit, dated decision.

---

## 1. Product objective

QND is intended to become a personal AI operating environment: one coherent system for personal/work information, projects, tasks, knowledge, files, AI assistance, agents, automation, and integrations.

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

### Existing Foundation and owner packages

The project conversation records uploads with these names:
- `qnd_foundation_prototype_0.1.2.zip`
- `QND_OWNER_ACCESS_0.1.3.zip`
- `SHA256SUMS_QND_OWNER_ACCESS_0.1.3.txt`
- `QND_OWNER_CREDENTIALS_0.1.3.txt`

Their contents have **not** been inspected as part of this master-plan review. Do not assume their internal structure, completeness, or compatibility. Before implementing a replacement Foundation, inspect the relevant archives, compare their code/schema/tests with this repository, and preserve reusable work. Never commit credentials, API keys, tokens, private keys, or credential-file contents to Git.

The repository was previously observed as public. Confirm visibility before adding any sensitive material. This document contains no credentials.

## 4. Target architecture (proposed; not yet implemented)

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

## 6. Approved working roadmap

### QND 0.2 — Foundation reconstruction and expansion (next milestone)

Purpose: turn the prototype into a maintainable, testable foundation without losing current user data.

Work:
- inspect and inventory the existing Foundation/Owner archives before choosing what to reuse;
- inspect the complete repository and current CI workflows;
- define domain entities, IDs, relationships, validation rules, and migrations;
- separate Android UI from application/domain/data layers;
- replace ad hoc JSON-in-SharedPreferences persistence with a structured local database (Room/SQLite is the current candidate);
- provide a safe, tested migration path for existing entities/tasks;
- establish a Python Foundation only if archive inspection and the chosen client/server boundary justify it;
- define API contracts before connecting remote components;
- add unit, persistence, migration, and integration tests;
- keep secrets out of source control and add configuration documentation.

Acceptance criteria:
- existing user records survive upgrade/migration;
- create/read/update/delete works for core records;
- relationships and validation are tested;
- data survives app restarts;
- export and backup/restore have tests;
- CI builds the APK and runs automated tests;
- architecture and API contracts are documented;
- no credentials are committed.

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

The next work must proceed in this order:

1. **Preserve and inspect inputs:** inventory the four uploaded packages/files, verify archive checksums where available, inspect their contents, and identify reusable code, schemas, tests, and documentation. Treat credential material as sensitive and do not expose or commit it.
2. **Repository audit:** inspect the full tree, Gradle configuration, manifest, workflows, tests, and current branch/commit. Record exact findings.
3. **Gap analysis:** compare the existing Android prototype and any reusable Foundation package against the target domain model.
4. **Architecture decision record:** settle local-first versus server-backed responsibilities, canonical schema, migration strategy, and API boundary based on evidence.
5. **Implement QND 0.2 in small reviewable commits:** tests and CI with each meaningful increment.
6. **Verify the installed-app path:** build a new APK, verify artifact checksum, and run automated tests; distinguish CI success from real-device validation.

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

**Current milestone:** QND 0.2 — not yet started as an implementation milestone.  
**Current product state:** early Android prototype; user has installed and opened it.  
**Current next action:** inspect the uploaded Foundation/Owner packages and audit the full repository before deciding what to reuse or replace.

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

- **2026-12-02:** Adopted a foundation-first roadmap. The Android prototype is retained as the first client; the target is a provider-neutral, local-first personal AI operating environment. QND 0.2 begins with archive inspection and repository audit, not a speculative rewrite.


## 10. External AI workspace research and chat continuity — 2026-12-02

A separate research session was conducted while the owner prepared source files for upload. It focused on integrated AI workspaces and their relevance to QND.

**Canonical session records (research only; not approved architecture):**
- Full available user-visible transcript: `docs/research/2026-12-02-workspace-research-chat-transcript.md`
- Structured findings, provenance, caveats, and non-decisions: `docs/research/2026-12-02-workspace-research-findings.md`
- Next-chat handover and execution workflow: `docs/handover/2026-12-02-chat-handover.md`

**Research candidates:** SII-Holos/Synergy, istota-project/Istota, zai-org/Synapse, HOROAI/horo-memory, richarvey/OmniMem, UseAgent, and an unverified OpenRecall lead. No candidate was selected, adopted, installed, built, benchmarked, or integrated.

**Preliminary research hypothesis (not an approved decision):** QND should own canonical records, evidence provenance, decisions, and lifecycle state independently of replaceable agent runtimes. Durable state should survive ephemeral compute; derived indexes should be rebuildable; permissions should be explicit and revocable; improvement promotion should require human approval and independent evaluation.

**Evidence boundary:** repository README and selected documentation were fetched through the GitHub integration. No source-level implementation audit, live deployment, recovery test, security test, or comparative benchmark was performed. OpenRecall was not verified in this session.

**Transcript fidelity:** the companion transcript preserves the user-visible messages and assistant replies available in the chat context, but is not a raw ChatGPT export. Hidden system/developer messages, tool payloads, intermediate tool outputs, and platform “Skipped” placeholders are not reproduced. Do not claim byte-for-byte capture of the entire platform conversation.

**Repository preservation branch:** `qnd/continuity-2026-12-02-workspace-research`, based on `main`. Draft PR #5 is open against `main`: https://github.com/ahaggag036/QND-new/pull/5. It is unmerged; mergeability was false at PR creation and must be rechecked before any merge.

**Exact next action:** continue from `docs/handover/2026-12-02-chat-handover.md`. Restore CORE-001 and CH-01..CH-12 verbatim from the original QND library before converting research hypotheses into requirements or architecture decisions. Then conduct a source-level comparative audit using one fixed workload.
