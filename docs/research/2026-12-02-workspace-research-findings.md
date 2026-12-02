# QND — AI Workspace Research Findings & Decision Register

- Date: 2026-12-02
- Status: Research record; no architecture decision approved.
- Repository: https://github.com/ahaggag036/QND-new
- Related transcript: [Conversation transcript](2026-12-02-workspace-research-chat-transcript.md)

## 1. Research objective

Identify integrated AI workspaces and architectural components that may inform QND, prioritizing persistent work across sessions, durable state, agent execution, knowledge/memory, permissions, automation, multi-device access, and recovery. The aim is not to select a product by feature count or to turn QND into a thin wrapper around one runtime.

## 2. Projects examined

### Synergy — SII-Holos

Repository: https://github.com/SII-Holos/synergy

Evidence collected in this chat:
- README reviewed.
- Architecture documentation paths requested from the `dev` branch: `docs/architecture/README.md`, `session-and-messages.md`, `execution-boundaries.md`, `cortex.md`, `workflows.md`, `agent-storage.md`, and `docs/reference/storage-and-paths.md`.
- The assistant reported durable sessions, workspace/library storage, agent delegation, workflow constructs (Plan, Blueprint, Lattice, Light Loop), centralized tools/permissions, SQLite with PostgreSQL option.
- Reported limitation: a single runtime owns the storage space; simultaneous writer runtimes and automatic failover are not supported.
- Reported risk: `full_access` bypasses refusal and approval boundaries.
- No source code was cloned, built, or executed. No recovery/failover test was run.

### Istota — istota-project

Repository: https://github.com/istota-project/istota  
Documentation: https://istota.cynium.com/docs/

README was fetched through GitHub integration. Reported features include:
- Personal AI operating system with first-class web UI.
- Persistent memory, background jobs, modules/apps, feeds/briefings, health/location/money records.
- SQLite durable task queue with retries, confirmations, cancellation, streamed events, usage records.
- Markdown memory, conversation search, temporal knowledge graph, reusable playbooks.
- Runtime isolation, filesystem sandboxing, network restrictions, credential proxy/broker.
- Deployment constraints: dedicated Debian 13 machine/VM or Apple Silicon Mac running a Linux VM; pre-1.0 software; local VM pauses when Mac sleeps.

Security documentation fetched:
https://github.com/istota-project/istota/blob/main/docs/deployment/security.md

Security details in the fetched excerpt:
- Supported deployment is a dedicated Debian 13 host/VM with tasks in bubblewrap sandboxes.
- The stack requires a narrowly configured seccomp/AppArmor grant to build the sandbox; this is why the host must be dedicated.
- If tasks run without the sandbox, cross-user data exposure and credential exposure risks increase.
- The document describes per-task environment cleaning and filesystem visibility restrictions.
- This is documentation review, not an independent security audit or penetration test.

### Synapse — zai-org

Repository: https://github.com/zai-org/Synapse

README fetched through GitHub integration. Reported capabilities:
- Self-hosted conversation-centric runtime for digital teammates.
- Shared conversations among humans, native actors, bridged remote agents, and external IM identities.
- Workspace-level grants for plugins, skills, devices, sandboxes, event sources, and memory.
- Paired desktop/server/cloud devices expose filesystem, CLI, browser, and computer-use capabilities through authorization.
- Session-scoped sandboxes may be local process, Docker, or off-box E2B-compatible VM.
- Durable content-addressed snapshots preserve files after ephemeral compute is destroyed.
- Unified revocable `workspace_resource_grants` ledger.
- README explicitly says early design/implementation phase; schemas/runtime contracts may change; sandbox is opt-in and off by default.

### HORO Memory — HOROAI

Repository: https://github.com/HOROAI/horo-memory

README fetched through GitHub integration. Reported capabilities:
- Operational memory and observable learning layer for replaceable agent runtimes.
- Append-only event ledger with hashes, provenance, evidence, metrics, and database guards.
- Markdown vault as portable human-readable record; optional rebuildable Graphify index.
- HTTP API and MCP.
- Human approval and fresh evaluation required before promotion of proposed improvements.
- Security limitations stated by project: trusted single operator/multiple workspaces; no enterprise identity, per-user roles, application-data encryption, audit signing, rate limiting, or multi-node DB in the described first release.

### OmniMem — richarvey

Repository: https://github.com/richarvey/OmniMem

README fetched through GitHub integration. Reported capabilities:
- Persistent memory across sessions, projects, and machines via MCP.
- Episodic, project context, knowledge, preferences, and skills memory types.
- Local single-process deployment with SQLite and local ONNX embeddings, with optional external model features.
- Tracks abandoned approaches and prior failures.
- No independent benchmark or recovery test was performed.

### OpenRecall — Twigpine

Repository cited in the assistant answer: https://github.com/Twigpine/openrecall

The E2E-encryption description was not independently fetched or verified during this chat. Treat this as an unverified lead only; do not use it to make an architectural decision until the repository and security design are inspected.

## 3. Preliminary comparison (not a product ranking)

| Project | Research value for QND | Main unresolved question |
|---|---|---|
| Synergy | Integrated runtime, sessions, delegation, workflows, storage | Storage ownership, failover, exact permission semantics, maturity |
| Istota | Personal OS, modules, durable tasks, inspectable memory | Dedicated-host sandbox requirements, multi-user boundaries, upgrade maturity |
| Synapse | Shared conversation runtime, grants ledger, remote devices | Early maturity, persistence/recovery guarantees, sandbox defaults |
| HORO Memory | Evidence-backed operational learning and approval lifecycle | Single-operator security limits, integration effort, evaluation validity |
| OmniMem | Cross-session memory and abandoned-approach recall | Retrieval quality, provenance/contradiction handling, durability guarantees |
| UseAgent | Event-sourced execution, isolated agents, integrations (as previously compared) | Revalidate current architecture and operational constraints |
| OpenRecall | Potential privacy-preserving memory | Unverified; inspect source and threat model first |

## 4. QND-specific architectural hypotheses

These are research hypotheses, not approved requirements or architecture decisions:

1. QND should own its canonical domain records, decision history, evidence provenance, and lifecycle state independently of any replaceable agent runtime.
2. Agent runtimes should be replaceable adapters; QND should not outsource its identity, memory truth, or project history to one provider.
3. Durable state and ephemeral compute should be separate. A failed or destroyed execution environment must not destroy task history, artifacts, evidence, or resumable state.
4. Every consequential agent action should be attributable to a run, actor, policy, tool, approval, and evidence record.
5. Derived indexes (embeddings, graph indexes, caches) should be rebuildable from canonical records and source documents.
6. Memory should preserve provenance and distinguish raw observations, user-approved decisions, hypotheses, rejected approaches, and validated outcomes.
7. Permissions should be explicit, scoped, revocable, and enforced outside model-generated instructions.
8. Evaluation and improvement proposals should not self-promote; human approval plus independent evaluation should gate promotion.
9. Clients (Android/Web/Desktop/API) should operate over shared domain services rather than maintain divergent business logic.

## 5. Preliminary research direction

Do not select Synergy, Istota, Synapse, UseAgent, or any other project as QND's foundation yet.

The next useful research step is a source-level comparative audit of the top candidates against one fixed QND workload, including:
- Create a project and capture its charter, evidence, decisions, tasks, and files.
- Delegate a task to an agent with scoped filesystem/network/tool permissions.
- Interrupt execution and recover the task without losing events or artifacts.
- Resume in a different session/client.
- Trace every claim and action to source evidence and approvals.
- Change the model provider without migrating canonical QND data.
- Export, back up, restore, and verify integrity.
- Revoke a permission and prove it is enforced.
- Run a controlled evaluation and prevent unapproved self-promotion.

Record observed behavior, code paths, tests run, test results, version/commit SHA, and limitations separately. README claims alone are not proof of runtime behavior.

## 6. Decision status

- No candidate selected.
- No external project adopted or integrated.
- No QND architecture approved by this research chat.
- No source code installed, built, or tested.
- No changes to the QND application runtime were made.
- This record is a research input only and must be reconciled with CORE-001 and CH-01..CH-12 after the original QND source library is restored.

## 7. Source and provenance policy

For each future research update, preserve:
- Exact repository URL and commit SHA or tag.
- Exact files/paths inspected.
- Date of inspection.
- Whether evidence came from README, design docs, source code, tests, or a live experiment.
- Exact test command and result for executed tests.
- Security claims as claims until independently validated.
- Licensing and deployment constraints.
- Unknowns and contradictions.

Never infer maturity, security, durability, or benchmark performance from marketing copy alone.
