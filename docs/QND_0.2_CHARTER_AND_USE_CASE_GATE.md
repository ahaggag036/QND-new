# QND 0.2 — Charter and Use-Case Gate

**Status:** Working decision brief; no product or architecture decision is approved by this document.  
**Basis:** QND_MASTER_PLAN.md v0.1, QND_0.2_ARCHIVE_RECOVERY_ASSESSMENT.md, 01_operating_charter.md, 02_runtime_protocol.md, and QND_RESEARCH_REGISTER_v0.1.md.

## 1. Why this gate comes before implementation

The recovered project record distinguishes the new QND entity from legacy QND Foundation 0.1.x, QCCE, NQD-UCS, and PAOOOO. The legacy Foundation is a local prototype, not the new QND runtime. Its code and schema may inform later work only after component-level technical review and an explicit reuse decision.

CORE-001 is marked RESEARCH / PROPOSAL — REVIEW REQUIRED. Its current framing is a governed cognitive-operational environment. It is not yet an approved product charter. The research register's self-organizing intelligence and adaptive multi-agent concepts are hypotheses, not mandatory first-release features.

The Android application is verified as a basic Kotlin/Compose prototype with local entity/task CRUD and SharedPreferences persistence. That baseline does not decide the product model or the future persistence architecture.

## 2. Working product hypothesis for owner review

QND is a user-governed environment for turning knowledge and intent into traceable work: understand a request, assemble relevant context and evidence, form a plan, organize tasks, execute only within granted authority, record outcomes, and make useful results reusable.

The central product loop is:

**Knowledge and context → decisions → plans → tasks → controlled execution → recorded results → reusable knowledge.**

This framing is consistent with the current project charter proposal and Master Plan. It remains a hypothesis until explicitly accepted, revised, or rejected by the project owner.

## 3. Candidate first use case

**Candidate UC-01 — Evidence-backed project workbench**

A user gives QND a project objective and relevant documents. QND helps structure the objective into a project, phases, and tasks; connects each important claim or decision to its source; tracks progress; and produces a reviewable result. The user remains the decision-maker.

Candidate end-to-end outcome:
- a project with a clear objective and non-goals;
- phases and linked tasks;
- source-linked notes or evidence records;
- a visible activity history;
- a final report whose claims can be traced to source material.

This is a proposed first use case, not a verified user requirement. It is intentionally narrow enough to evaluate without first building a multi-agent platform.

## 4. Candidate first-release boundaries

### Include in the first validated slice
- one primary user and one owner-controlled workspace;
- structured projects and tasks;
- source-linked notes/evidence;
- local persistence and portable export;
- explicit user review of plans and proposed changes;
- observable activity history;
- offline usefulness for core records.

### Defer unless requirements prove they are necessary
- dynamic multi-agent team formation;
- autonomous or self-organizing execution;
- remote workers and distributed orchestration;
- broad external integrations;
- background execution with consequential side effects;
- multi-user collaboration and cloud synchronization;
- provider-specific AI coupling;
- permanent autonomous memory.

These exclusions are scope proposals for the first slice, not permanent product prohibitions.

## 5. Candidate authority model

The following is a proposed policy vocabulary to make authority testable. It is not an authorization to execute external actions.

| Level | Candidate meaning | First-slice posture |
|---|---|---|
| A0 — Read | Read user-provided or already-connected information | Allowed within explicit data access |
| A1 — Local write | Create or update QND-owned local records | Allowed only on explicit user intent; reversible and logged |
| A2 — External action | Change an external service or publish/send content | Deferred; later requires per-action approval and scoped credentials |
| A3 — Consequential action | Financial, security-sensitive, destructive, or difficult-to-reverse action | Out of scope for the first validated slice |

The default should be the least authority needed for UC-01. A tool being technically available must never imply that QND is authorized to use it.

## 6. Requirements that must be settled before architecture selection

1. Primary user and workspace ownership.
2. The first one or two use cases and their measurable outcomes.
3. Supported input and output types.
4. Data classes and retention expectations.
5. Offline requirements and acceptable data-loss window.
6. Whether the first release is single-device or requires multiple clients.
7. The authority level permitted for each action.
8. Required audit trail and evidence provenance.
9. Backup, export, and restore expectations.
10. Evaluation tasks, baseline, and pass thresholds.

Until these are settled, Room, SQLite schema, FastAPI, PostgreSQL, an agent framework, and remote-worker architecture remain candidates rather than decisions.

## 7. Evaluation gate

The Master Plan calls for a baseline and CH-01..CH-12 before implementation architecture is selected. The precise definitions of those checks must be recovered from the authoritative CORE-001/library material and mapped without renaming or silently replacing them. This brief does not invent their contents.

For UC-01, the evaluation should at minimum distinguish:
- task outcome correctness;
- source traceability and unsupported-claim rate;
- plan completeness and user correction burden;
- duplicate or lost records;
- permission violations;
- recoverability after interruption;
- latency and cost, if a model provider is used.

Thresholds must be recorded before comparing candidate implementations. A single successful demonstration is not a baseline.

## 8. Architecture decision status

No new-QND persistence, backend, API, agent runtime, or sync architecture is selected by this brief.

The Android prototype remains a prototype. Legacy Foundation 0.1.x remains an isolated reference. Any future reuse requires a component-specific assessment against approved requirements.

A Room-based implementation experiment was opened in branch qnd-0.2/foundation-room-core and PR #3, then closed unmerged after review showed that it preceded the charter/use-case gate. It must not be merged or treated as the approved QND architecture.

## 9. Exit criteria for QND 0.2 charter gate

The gate is complete only when:
- CORE-001 is explicitly accepted, revised, or rejected;
- UC-01 is accepted or replaced by a concrete first use case;
- first-release non-goals and deployment boundary are explicit;
- the authority model is approved;
- requirements trace to acceptance checks;
- CH-01..CH-12 are recovered from their authoritative source and mapped;
- a baseline and pass thresholds are recorded;
- architecture decisions are written only after the preceding items are stable.

**Next implementation work after this gate:** translate the approved use case into a traceable requirements/test matrix, run the baseline, then select the smallest architecture that satisfies it.


## 10. Companion requirements draft

A draft requirements traceability matrix and six UC-01 acceptance scenarios are available in [`docs/QND_0.2_REQUIREMENTS_TRACEABILITY_DRAFT.md`](QND_0.2_REQUIREMENTS_TRACEABILITY_DRAFT.md). It uses QREQ identifiers for this working draft and does not invent or replace the authoritative CH-01..CH-12 definitions. Owner decisions, CH source recovery, and baseline thresholds remain blocking items.
