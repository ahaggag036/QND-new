# QND — Chat Handover: Workspace Research (2026-12-02)

## Read these first in the next chat

1. This handover.
2. [Conversation transcript](../research/2026-12-02-workspace-research-chat-transcript.md) — user-visible conversation record and explicit fidelity limitations.
3. [Research findings](../research/2026-12-02-workspace-research-findings.md) — structured research, provenance, unknowns, and non-decisions.
4. `QND_MASTER_PLAN.md` — project continuity anchor.
5. Existing archive recovery and requirements documents before making QND design decisions.

## Why this handover exists

The user granted freedom to conduct useful QND-related work while preparing source files for GitHub upload. The work in this chat focused on researching integrated AI workspaces and comparing their architecture to the QND vision and UseAgent.

The user then explicitly requested that the chat and work be preserved through GitHub so the next chat can resume without losing the sequence, conclusions, or workflow.

## Work completed in this chat

- Reviewed the README of SII-Holos/Synergy and requested architecture documents from its `dev` branch.
- Reviewed README files from istota-project/istota, zai-org/Synapse, HOROAI/horo-memory, and richarvey/OmniMem.
- Fetched Istota's `docs/deployment/security.md`.
- Identified the important architectural distinction between canonical durable state and ephemeral execution compute.
- Drafted preliminary QND hypotheses around canonical records, provenance, durable execution, replaceable runtimes, scoped permissions, rebuildable indexes, and human-gated learning.
- Preserved the visible conversation in the companion transcript, with explicit disclosure that this is not a raw platform export.

## Current research conclusions (not approved architecture)

- Synergy: promising integrated runtime/workspace candidate; storage ownership and failover limitations need source-level validation.
- Istota: unusually complete personal operating-system concept; dedicated-host sandbox model and deployment constraints need evaluation.
- Synapse: interesting shared-conversation and unified grants-ledger model; early maturity is a major qualification.
- HORO Memory: highly relevant pattern for evidence-backed operational memory and human-approved improvement lifecycle.
- OmniMem: relevant for cross-session memory and explicit recall of abandoned approaches.
- UseAgent remains a comparator, not an assumed winner.
- OpenRecall is an unverified lead only.

No project was selected, adopted, installed, built, benchmarked, or integrated. No QND runtime implementation was changed.

## Next workflow

### Phase A — restore source truth
1. Obtain the user's prepared source files and the QND master library archive.
2. Extract CORE-001 verbatim and determine its approval state.
3. Recover CH-01..CH-12 verbatim, with archive path and section provenance.
4. Do not reconstruct missing charter/CH text from names or summaries.

### Phase B — close requirements traceability
1. Reconcile CH-01..CH-12 against QREQ-001..QREQ-012 and UC-01 acceptance scenarios.
2. Mark every mapping as direct, derived, conflict, gap, or unresolved.
3. Keep owner decisions open until the user explicitly approves them.
4. Update the requirements draft and master plan with exact evidence.

### Phase C — continue external workspace research
1. Pin exact commit SHAs/tags for Synergy, Istota, Synapse, HORO Memory, OmniMem, and UseAgent.
2. Inspect implementation code, not just README/docs.
3. Build one common workload and run it against candidates where feasible.
4. Test durability, interruption/recovery, permission revocation, provenance, export/restore, provider replacement, and evaluation controls.
5. Verify OpenRecall's repository and threat model before retaining it as a candidate.
6. Produce a decision matrix with measured results and explicit unknowns; do not choose based on feature counts.

### Phase D — QND architecture decision gate
Only after source recovery and comparative evidence:
1. Propose boundaries between QND-owned core records and replaceable execution runtimes.
2. Specify data ownership, event semantics, memory lifecycle, evidence provenance, permissions, recovery, and clients.
3. Record options, trade-offs, and owner decisions.
4. Do not implement the platform architecture before the charter/use-case gate is closed.

## Working rules carried forward

- Arabic is the conversation language.
- Do not use role-play councils or named specialist personas.
- Execute useful work rather than merely announcing plans.
- Separate proposal, owner decision, implementation, verification, and release.
- Do not claim a tool search, test, build, install, deployment, or benchmark unless it actually happened.
- Preserve exact source provenance and contradictions.
- Do not overwrite or merge into `main` without explicit need and approval.
- Work on a dedicated branch and use a reviewable PR.
- Never place secrets or credentials in repository content.
- Do not claim that a new chat has access to the entire platform transcript unless it reads the saved transcript; the transcript itself states its fidelity boundary.

## Repository state for this handover

- Repository: https://github.com/ahaggag036/QND-new
- Branch: `qnd/continuity-2026-12-02-workspace-research`
- Base: `main`
- Draft PR #5 is open against `main`: https://github.com/ahaggag036/QND-new/pull/5.
- PR #5 is unmerged and must remain subject to review; its mergeability was reported as false at creation, so inspect checks/conflicts before any merge.
