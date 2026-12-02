# QND 0.2 — Requirements and Traceability Draft

**Status:** Draft for owner review; not an approved product specification  
**Branch:** `qnd-0.2/requirements-traceability`  
**Date:** 2026-12-02  
**Inputs inspected:** `01_operating_charter.md`, `02_runtime_protocol.md`, `docs/QND_0.2_CHARTER_AND_USE_CASE_GATE.md`, and `QND_MASTER_PLAN.md`.

> This document creates a traceable working draft for the proposed UC-01. It does not claim to recover, rename, or replace the authoritative CH-01..CH-12 checks. Those definitions remain a blocking source-recovery item and must be mapped verbatim when available.

## 1. Evidence and status conventions

- **Source commitment:** explicitly stated in an inspected project source.
- **UC-01 derivation:** a proposed requirement needed to evaluate the candidate evidence-backed project workbench.
- **Open:** insufficient source detail or an owner decision is still required.
- **Proposed:** a testable draft, not an authorization to build or execute.

The operating charter requires separation of exploration, proposal, decision, implementation, and verified result; it also requires separation of the assistant-development track from the new QND entity. The runtime protocol requires intent/mode preservation, explicit problem framing, evidence classification, adversarial review, verification, and honest reporting of what was and was not independently validated.

## 2. Candidate UC-01 boundary

**UC-01 — Evidence-backed project workbench (candidate only):** a single owner gives QND a project objective and source documents; QND structures the objective into a project, phases, and tasks; links important notes/claims to their source; tracks activity; and produces a reviewable result. The owner remains the decision-maker.

**Candidate first-slice constraints from the gate brief:**
- one primary user and one owner-controlled workspace;
- structured projects and tasks;
- source-linked notes/evidence;
- local persistence and portable export;
- explicit owner review before applying proposed changes;
- observable activity history;
- useful core records while offline.

**Proposed exclusions:** multi-agent self-organization, autonomous external actions, remote workers, broad integrations, multi-user collaboration, cloud sync, and permanent autonomous memory. These are deferred scope proposals, not permanent prohibitions.

## 3. Draft requirements traceability matrix

| ID | Requirement | Basis | Proposed acceptance evidence | Status |
|---|---|---|---|---|
| QREQ-001 | Preserve the distinction between the assistant-development track and the new QND entity. A capability shown in chat must not be reported as implemented in QND. | Operating Charter §1 | Review product docs and release notes; every capability claim links to a QND implementation/test artifact or is labelled proposal. | Proposed |
| QREQ-002 | Preserve lifecycle status: exploration, proposal, decision, implementation, and verified result must remain distinguishable. | Operating Charter §3 | Inspect decision records and a sample feature lifecycle; no proposal is presented as an approved decision or shipped capability. | Proposed |
| QREQ-003 | Capture a project objective, scope, exclusions, constraints, evidence, assumptions, unknowns, and success/failure conditions. | Runtime Protocol Phases 0–1 | Given a fixed project brief, the generated project record contains each field; omissions are explicitly marked unknown rather than silently invented. | UC-01 derivation |
| QREQ-004 | Represent the UC-01 project, phases, and tasks as structured records with stable relationships. | Charter Gate §3; UC-01 derivation | Create a project with multiple phases and linked tasks; reload and export it; verify identifiers and relationships remain intact. | UC-01 derivation |
| QREQ-005 | Attach provenance to material claims, decisions, and notes so a reviewer can reach the supporting source. | Charter Gate §3; Runtime Protocol Phases 3 and 8 | For a fixed source pack, inspect each material claim in the final report; each is source-linked or explicitly labelled inference, hypothesis, assumption, or unknown. | UC-01 derivation |
| QREQ-006 | Keep source-derived facts, sourced interpretations, inferences, hypotheses, assumptions, and unknowns distinguishable. | Runtime Protocol Phase 3 | Run a labelled evidence-set test; verify the output preserves the six categories and does not promote unsupported claims to facts. | Source commitment |
| QREQ-007 | Require explicit owner review before applying proposed local changes; technical tool availability alone does not grant authority. | Charter Gate §4–5 | Submit a plan that proposes record changes; verify no write occurs before owner approval, and the approval/result is recorded. | Proposed |
| QREQ-008 | Maintain an observable activity history for project changes and review outcomes. | Charter Gate §3–4; UC-01 derivation | Create, edit, approve, and reject sample changes; verify actor, time, action, target, and outcome are inspectable. Exact schema remains open. | UC-01 derivation |
| QREQ-009 | Keep core project records useful offline and provide portable export. | Charter Gate §4 | Create and edit records with network disabled; restart the client; verify persistence; export and validate a documented portable representation. | Proposed |
| QREQ-010 | Verify implementation claims with appropriate evidence and distinguish unit tests, integration tests, simulations, live provider calls, and independent review. | Runtime Protocol Phase 7; Operating Charter §3 | A release evidence report identifies each test class and exact result; simulated or local success is never described as live integration success. | Source commitment |
| QREQ-011 | Challenge proposed solutions with failure modes, counterarguments, simpler alternatives, and evidence that could reverse the recommendation. | Runtime Protocol Phases 2 and 6 | A design decision record includes at least one alternative, a do-less option, a material failure analysis, and a reversal condition. | Source commitment |
| QREQ-012 | Record baseline results and predeclare evaluation thresholds before comparing candidate implementations. | Charter Gate §7; Master Plan §7 | A versioned evaluation protocol is committed before candidate comparison; raw results and threshold rationale are retained. | Proposed |

## 4. UC-01 acceptance scenario set

These scenarios define a proposed minimum evaluation pack. They are not the missing CH-01..CH-12 checks.

### S-01 — Project structuring
**Given** a fixed objective with explicit scope, exclusions, constraints, and deadline, **when** the owner asks QND to structure it, **then** QND proposes one project, ordered phases, and linked tasks; preserves the supplied constraints; and marks missing details as unknown.

Evidence: exported project record, task relationships, and review screen/log.

### S-02 — Source-grounded result
**Given** a small source pack containing supporting, conflicting, and irrelevant passages, **when** QND prepares a project brief, **then** each material factual claim links to a source location; conflicting evidence is not hidden; and unsupported conclusions are labelled.

Evidence: report, source links, and claim-to-source audit sheet.

### S-03 — Owner approval boundary
**Given** a proposed set of local record changes, **when** QND generates the plan, **then** records remain unchanged until explicit approval; after approval only the approved changes are applied; rejection leaves the records unchanged.

Evidence: before/after export, approval event, and activity history.

### S-04 — Persistence and offline continuity
**Given** saved projects and tasks, **when** the client is restarted and network access is unavailable, **then** core records remain readable and editable; a subsequent export contains the saved state.

Evidence: reproducible test log and export checksum.

### S-05 — Interruption and recovery
**Given** a project operation interrupted between proposal and approval, **when** the application restarts, **then** the system shows whether the operation was proposed, approved, applied, or failed; it must not silently repeat an unapproved write.

Evidence: fault-injection test log and persisted operation state.

### S-06 — Honest verification report
**Given** a mix of unit tests, simulated adapter tests, and an unavailable external provider, **when** QND reports validation, **then** it separates each evidence class and marks the external integration unverified.

Evidence: generated validation report compared against the test harness results.

## 5. Baseline protocol — draft, thresholds intentionally unset

Before selecting architecture or comparing implementations:

1. Freeze the UC-01 source pack and version its file hashes.
2. Freeze the six scenarios above and the expected outputs/ground-truth annotations.
3. Define the scoring rubric and numerical pass thresholds with the owner before running candidates. Do not infer thresholds from observed results.
4. Record the candidate version, environment, model/provider, configuration, and test data.
5. Run each scenario repeatedly where nondeterminism applies; retain all outputs, not only the best run.
6. Score task correctness, source traceability, unsupported-claim rate, owner correction burden, record integrity, permission violations, recovery correctness, latency, and cost where applicable.
7. Report failures and regressions as well as successes. No architecture is selected merely because one demo passes.

**Threshold decision:** Open — owner approval required.  
**Baseline execution:** Not run — the scoring rubric, thresholds, and authoritative CH checks are not yet finalized.

## 6. Blocking source-recovery register

| Source item | Current evidence | Required action | Status |
|---|---|---|---|
| CORE-001 full charter and decision state | Master Library v1.1 is referenced in the archive assessment; current gate brief quotes its proposal status and broad framing. | Extract the complete authoritative charter, including its requirements and decision annotations; preserve wording and status. | Partial |
| CH-01..CH-12 authoritative definitions | Master Plan and gate brief require them, but their full definitions are not present in the two root documents inspected. | Recover exact definitions from the Master Library archive and map each to one or more QREQs/scenarios without renaming or rewriting. | Blocking |
| ORG-001 and related research hypotheses | Research register is present in the repository; no implementation authority follows from research status. | Review only after the charter/use-case boundary; preserve hypothesis labels. | Open |
| Owner decision on UC-01 and first-slice boundary | Current gate brief marks all as candidate proposals. | Record accept/revise/reject decisions explicitly. | Blocking |
| Authority model | A0–A3 is a proposed vocabulary in the gate brief. | Owner confirms allowed actions and approval semantics. | Blocking |
| Evaluation thresholds | No numeric thresholds are authorized in the inspected sources. | Agree thresholds before baseline run. | Blocking |

## 7. Decisions deliberately not made

This draft does **not** select:
- Room, SQLite schema, PostgreSQL, or any other persistence implementation;
- FastAPI or another backend/API framework;
- Kotlin domain module boundaries;
- agent orchestration framework or multi-agent design;
- remote workers, MCP runtime, or external integrations;
- cloud synchronization or multi-user deployment.

Those decisions depend on the accepted use case, recovered CH checks, approved authority boundary, and baseline evidence.

## 8. Next gate

The requirements draft is ready for review as a working artifact, but QND 0.2 is not implementation-ready until the authoritative CH-01..CH-12 definitions are recovered and mapped, the owner accepts or revises UC-01 and the authority boundary, and the baseline scoring thresholds are predeclared.

**Exact next action:** recover the Master Library v1.1 archive contents containing CORE-001 and CH-01..CH-12; add a verbatim source-to-QREQ mapping appendix; then request owner decisions on the remaining blocking items.
