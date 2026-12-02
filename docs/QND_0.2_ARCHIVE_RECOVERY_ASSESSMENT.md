# QND 0.2 — Archive Recovery, Integrity, and Reuse Assessment

**Assessment date:** 2026-12-02  
**Repository snapshot:** \`ahaggag036/QND-new\`, main commit \`1c0a988e69b77653ed125ecf3566be2ed6736c78\`  
**Assessment branch:** \`qnd-0.2/archive-audit\`  
**Status:** Archive integrity and source tests verified; product/architecture decisions remain open.

## 1. Executive result

The repository upload commit added seven ZIP packages and supporting project records. All seven ZIP archives passed ZIP integrity checks. The available checksum manifests were verified successfully:

| Package | Integrity result |
|---|---:|
| \`qnd_foundation_prototype_0.1.2.zip\` | ZIP PASS; outer SHA-256 matches published manifest |
| \`QND_OWNER_ACCESS_0.1.3.zip\` | ZIP PASS; 26/26 manifest entries match |
| \`QND_OWNER_ACCESS_0.1.3_AIMLAPI_PATCH.zip\` | ZIP PASS; 32/32 patch-manifest entries match |
| \`QND_MASTER_LIBRARY_v1.1_2026-11-26.zip\` | ZIP PASS; 37/37 library-manifest entries match |
| \`NQD_UCS_v0.1_bootstrap.zip\` | ZIP PASS; 3/3 payload hashes match |
| \`PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip\` | ZIP PASS; 5/5 manifest entries match |
| \`QCCE_Companion_Cognitive_Operating_Kit_v0.1.zip\` | ZIP PASS; no internal checksum manifest was present in the inspected inventory |

No archive had an unsafe path or exceeded the audit's 1 GiB uncompressed-size ceiling. Archives were inventoried without executing their contents. A separate safe-source export copied 116 source/document files and 12 repository-level documents, while excluding sensitive-named files and non-text state/binary members. The export did not include the owner credential file, runtime signing key, runtime SQLite database, recovery ZIPs, or \`.env\` files.

## 2. Reproduced source tests

The safe source export was unpacked into an isolated review directory. Test fixtures required by historical restore tests were included. The following test suites were run locally with Python 3.13.5 and pytest 9.0.2:

| Source tree | Test result |
|---|---:|
| Foundation 0.1.2 | 43 passed |
| Owner Access 0.1.3 | 61 passed |
| Owner Access 0.1.3 plus AIMLAPI patch | 65 passed |

Command:

\`\`\`bash
PYTHONPATH=src python -m pytest -q -W error::ResourceWarning
\`\`\`

\`python -m compileall -q src\` also passed for all three source trees.

These tests validate the packaged local prototype and its test adapters. They do **not** prove Windows ACL behavior, physical Android/Termux operation, remote access, production security, or a successful call to a real model provider.

## 3. What the legacy Foundation actually contains

### 3.1 Foundation 0.1.2

A Python 3.11+ package using the standard library, SQLite, and pytest for tests. It provides a single synthetic task path, task/step/attempt state, leases and fencing tokens, effect intents, capability checks, an ActionGateway, a local effect simulator, deterministic test model, report artifacts, and backup/restore.

It is explicitly a local prototype. Its tests use a deterministic adapter and a simulated provider; the package does not demonstrate a real LLM, a remote worker, or an external provider integration.

### 3.2 Owner Access 0.1.3

This is an extension of 0.1.2, not a new distributed platform. The runtime grows from 1,075 to 1,497 lines and adds:

- one local owner identity;
- salted scrypt verifiers for owner access and recovery secrets;
- short-lived owner sessions and credential rotation/recovery;
- owner freeze/resume, grant/session revocation, and authenticated backup;
- an append-only events table and a simple evidence-record table;
- stronger restrictions around worker-asserted provider outcomes.

The runtime remains single-node and SQLite-backed. \`worker_id\` is a caller-supplied local identifier, not a remote authenticated identity. There is no Worker Enrollment service, HTTP API, mTLS transport, remote Assignment/Outbox, Worker Journal, or remote Artifact API in the package.

The runtime schema is version 1; the inspected source does not contain a general migration framework for the proposed remote Schema 2.

### 3.3 AIMLAPI patch

The patch adds \`qnd_foundation.aimlapi\`, a small explicit OpenAI-compatible HTTP client and CLI. It is intentionally isolated from \`MissionRunner\`, \`Runtime\`, and \`ActionGateway\`; importing the module does not call the network. It can list provider model IDs and send an explicitly requested chat-completion request when invoked.

The patch evidence records that DNS resolution for \`api.aimlapi.com\` failed during its provider test. The API key's validity is therefore **unknown**; the provider did not receive the request. The default model identifier in the patch is a requested default, not a verified available model ID.

### 3.4 Remote Access Foundation 0.1 specification

\`QND_REMOTE_ACCESS_FOUNDATION_0.1_SPEC_AR.md\` is a detailed proposal based on Owner Access 0.1.3. It describes a single Control Plane, one remote Worker, outbound HTTPS long polling, mTLS enrollment, a fixed fixture-inspection operation, worker journal, artifact verification, and staged LAN/WAN acceptance.

The document itself says it is a draft/specification and that no remote worker or published Control Plane exists. It is not evidence of an implemented remote system and is not an approved architecture for the new QND track.

## 4. Project identity and archive boundaries

The recovered \`QND_MASTER_LIBRARY_v1.1_2026-11-26.zip\` is the most important historical/conceptual source in this upload. Its start-here guide and decision register explicitly distinguish:

1. the new QND research/design track;
2. legacy QND Foundation 0.1.x;
3. QCCE, the assistant's separate cognitive-method development track.

The library's rule is that legacy 0.1.x is archived and isolated. No component is to be reused in the new QND project without independent technical review and a separately recorded decision. Its \`CORE-001\` operational charter is marked \`RESEARCH / PROPOSAL — REVIEW REQUIRED\`, not finally approved. It proposes a governed cognitive-operational environment and explicitly does not require multi-agent orchestration, self-organizing behavior, or permanent memory in the first release.

The root-level \`QND_RESEARCH_REGISTER_v0.1.md\` is also present in the repository. It records ORG-001/002/003, COG-001, EXP-001, EVAL-001, and SRC-001..006. The missing v0.3 register and the other historical gaps noted in the library remain unverified/unavailable.

Other uploaded packages are separate tracks and must not be merged by name similarity:

- \`NQD_UCS_v0.1_bootstrap.zip\` identifies project \`NQD-01 / NQD World\`, a project-continuity dossier. It is not the QND Foundation package.
- \`QCCE_Companion_Cognitive_Operating_Kit_v0.1.zip\` describes an assistant working-method kit, not the QND entity.
- \`PAOOOO_WT_GATE1_BOOTSTRAP_0.1.zip\` is a separate Paoooo gate bootstrap.

## 5. Security finding — public repository exposure

At the time of inspection, \`QND-new\` was public. The tracked repository includes \`QND_OWNER_CREDENTIALS_0.1.3.txt\`. The Owner Access guide states that this separate file contains the Owner ID, Owner Access Secret, and Owner Recovery Secret in plaintext.

Both \`QND_OWNER_ACCESS_0.1.3.zip\` and the AIMLAPI patch ZIP contain, by verified archive inventory:

- \`QND_STATE/runtime-signing.key\`
- \`QND_STATE/runtime.sqlite3\`
- \`QND_INITIAL_RECOVERY.zip\` (in the patch archive; the owner release manifest also lists it in the base archive)

The security audit and README explicitly state that recovery ZIPs are unencrypted and contain the runtime signing key and runtime data. The published owner package therefore contains sensitive state, even though the plaintext owner credential file is described as separate from the ZIP.

**Security disposition:** Treat the owner access/recovery secrets and runtime signing key in the public release as compromised. Do not reuse the preinitialized public owner state. Rotate/revoke the owner access and recovery secrets, replace the runtime signing key/state, and remove sensitive artifacts from public distribution. Deleting a file in a later commit does not erase it from Git history; if the repository remains public, history cleanup and a private storage location are required. No secret values or key bytes were opened, copied, or printed during this assessment.

## 6. Reuse assessment

| Legacy component | Assessment for new QND |
|---|---|
| SQLite task/step/attempt/lease/fencing implementation | Useful reference candidate; not approved for direct reuse |
| Capability signing and ActionGateway | Useful security/workflow reference; prototype-specific and local-only |
| Owner console and credential model | Legacy local-admin implementation; do not import preinitialized identity/state |
| Evidence records table | Too small to satisfy the new QND evidence/belief/claim model by itself |
| MissionRunner | Demonstrates one deterministic task path; not a general orchestration architecture |
| AIMLAPI client | Optional isolated provider adapter; no verified provider connectivity |
| Remote Access spec | Candidate design reference only; requires separate review and approval |
| QND Master Library v1.1 | Preserve as conceptual/history/research source; not runtime code |
| NQD UCS / QCCE / PAOOOO packages | Separate project tracks; no automatic integration |

The new QND should be specified from its accepted use cases and operational charter. The old Foundation may inform threat modeling, failure handling, and test design, but its schema, owner model, task model, and runtime boundary must not silently become the new architecture.

## 7. Required next work

1. Address public-repository exposure before reusing any Owner Access state or credentials.
2. Preserve the seven original archives as historical inputs, but do not use the preinitialized Owner Access state as the new runtime.
3. Review CORE-001 with the project owner; keep it marked as a proposal until explicitly accepted or revised.
4. Select the first concrete QND use cases, user/deployment boundary, and maximum authority level.
5. Turn the accepted charter into traceable requirements and run CH-01..CH-12 baseline tests.
6. Only then create architecture decision records for domain model, persistence, API, worker/agent boundary, and client responsibilities.
7. If legacy code is considered for reuse, assess each component independently against those requirements and record a decision before copying it.

**No new QND database, backend framework, agent framework, or remote-access architecture is selected by this assessment.**
