# QND Research Register — v0.1

**Purpose:** A durable, low-complexity index for concepts, architecture ideas, modules, protocols, tools, integrations, experiments, decisions, and research sources relevant to the prospective QND entity.

**Boundary:** This register belongs to the QND-entity research/design track. The assistant's own cognitive-development track (QCCE) remains separate. Only validated methods or findings may cross between the tracks.

## 1. Identifier rule

Use stable identifiers in the form `DOMAIN-NNN` (three-digit sequence within each domain), for example `ORG-001` or `EXP-001`.

- An identifier is permanent and is never reused.
- Do not encode status or version in the identifier; status can change without changing identity.
- Every record has one primary domain and may link to records in other domains.
- External references use `SRC-NNN`.
- A tool is indexed by its role in the architecture (for example, `INT-001` for an integration or `ACT-001` for an execution tool), not merely by its product name.

## 2. Domain registry

| Prefix | Domain | Includes |
|---|---|---|
| CORE | Mission and foundational principles | Purpose, boundaries, design principles |
| COG | Cognition and reasoning | Reasoning modes, metacognition, problem understanding |
| ORG | Organization and orchestration | Task decomposition, team formation, role allocation, coordination topology |
| EXP | Expertise and knowledge network | Verified human experts, evidence-grounded dossiers, expertise mapping |
| MEM | Memory and world model | Long-term memory, knowledge graphs, episodic/procedural memory, learning records |
| ACT | Action and execution | Research, coding, tool use, execution workflows |
| INT | Integrations and protocols | APIs, agent-to-agent, agent-to-tool, connectors |
| GOV | Governance and control | Permissions, safety, human approval, auditability |
| EVAL | Evaluation and evolution | Benchmarks, metrics, quality gates, improvement loops |
| INF | Infrastructure and runtime | Models, hosting, compute, storage, deployment |
| UX | User experience and interaction | Interfaces, user workflows, multimodal interaction |

## 3. Lifecycle statuses

Statuses are descriptive labels, not part of the identifier:

- `SEED` — an initial idea, not yet researched.
- `RESEARCH` — under investigation; evidence is being gathered.
- `SUPPORTED` — supported by credible sources, but not necessarily tested in our design.
- `TESTED` — tested in a documented experiment or implementation.
- `DECIDED` — explicitly agreed as a project decision.
- `PARKED` — intentionally deferred.
- `REJECTED` — rejected, with the reason recorded.

Keep evidence strength separate from lifecycle status. A `SUPPORTED` item must still state what kind of evidence supports it and what remains uncertain.

## 4. Record template

For each new item, record:

1. **ID and title**
2. **Kind:** concept / hypothesis / architecture / module / protocol / tool / integration / experiment / decision / source
3. **Status**
4. **Definition:** one or two precise sentences
5. **Evidence:** sources, tests, observations, or explicit lack of evidence
6. **Dependencies and related IDs**
7. **Open questions / limitations**
8. **Change history**

## 5. Initial research records

### ORG-001 — Self-organizing cognitive intelligence
- **Kind:** Research framing / working hypothesis
- **Status:** RESEARCH
- **Definition:** A system that interprets a task, discovers what capabilities and knowledge it requires, assembles a task-appropriate set of expertise resources and execution agents, selects a coordination structure, monitors progress, and revises its organization when evidence indicates a mismatch or failure.
- **Important qualification:** This is our umbrella research label, not a claim that there is one established technology or universally accepted discipline with this exact name.
- **Related:** ORG-002, ORG-003, COG-001, EXP-001, EVAL-001.

### ORG-002 — Dynamic, task-specific team formation
- **Kind:** Architecture concept
- **Status:** RESEARCH
- **Definition:** Select or compose a team for a particular task rather than assuming one fixed roster is suitable for every task.
- **Research lead:** DyLAN (SRC-003) is a relevant example of task-oriented agent selection and dynamic collaboration.
- **Open question:** How do we select *knowledge sources grounded in real human experts* as well as runtime AI workers, without confusing the two?

### ORG-003 — Adaptive coordination topology
- **Kind:** Architecture concept
- **Status:** RESEARCH
- **Definition:** Choose or revise the structure of coordination (for example, centralized, hierarchical, or decentralized) according to task structure, dependencies, scale, uncertainty, and failure tolerance.
- **Research lead:** GPTSwarm (SRC-005) studies optimization of agent graphs and their information-flow connections.
- **Open question:** Which parts of the topology should be decided before execution, and which should be allowed to change during execution?

### COG-001 — Metacognitive capability assessment
- **Kind:** Cognitive mechanism hypothesis
- **Status:** RESEARCH
- **Definition:** Assess whether a worker or capability resource is suitable for a given subtask, track uncertainty and observed performance, and trigger delegation or reassignment when the match is weak.
- **Research lead:** MetaCogAgent (SRC-006) is a 2026 preprint proposing self-assessment, adaptive delegation, and capability-profile updates. Its reported results should be treated as author-reported preprint evidence pending independent replication.

### EXP-001 — Evidence-grounded real-expert dossier
- **Kind:** Knowledge model / design principle
- **Status:** RESEARCH
- **Definition:** Represent a real, identifiable human expert through traceable public works, methods, claims, domain boundaries, and critiques. The dossier represents knowledge derived from sources; it does not impersonate the person or imply endorsement or direct consultation.
- **Important distinction:** An LLM agent assigned an “expert” role is not automatically a real human expert dossier. These must remain separate resource types.

### EVAL-001 — System-level coordination evaluation
- **Kind:** Evaluation framework concept
- **Status:** RESEARCH
- **Definition:** Evaluate not only final task accuracy but also team-selection quality, delegation appropriateness, coordination overhead, duplicate work, conflict resolution, recovery, cost, latency, and evidence quality.
- **Open question:** Which metrics predict reliable performance on unseen tasks rather than merely rewarding a successful single run?

## 6. Initial source register

### SRC-001 — Multi-Agent Coordination across Diverse Applications: A Survey
- **Authors:** Lijun Sun et al.
- **Date:** 2025 preprint record
- **Use:** Frames coordination around what/why/who/how and discusses agent grouping, dependencies, and coordination structures.
- **URL:** https://arxiv.org/abs/2502.14743
- **Evidence note:** Survey/preprint; useful conceptual map, not itself experimental validation of a QND architecture.

### SRC-002 — AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors
- **Authors:** Weize Chen et al.
- **Venue:** ICLR 2024
- **Use:** Collaborative groups of LLM expert agents and analysis of emergent collaboration behaviors.
- **URL:** https://proceedings.iclr.cc/paper_files/paper/2024/hash/578e65cdee35d00c708d4c64bce32971-Abstract-Conference.html
- **Evidence note:** “Expert agents” here are system agents; this does not establish retrieval of real, named human experts' knowledge.

### SRC-003 — A Dynamic LLM-Powered Agent Network for Task-Oriented Agent Collaboration (DyLAN)
- **Authors:** Zijun Liu, Yanzhe Zhang, Peng Li, Yang Liu, Diyi Yang
- **Date:** 2023 arXiv submission; later revisions recorded on arXiv
- **Use:** Candidate-team selection based on an Agent Importance Score, followed by dynamic collaboration.
- **URL:** https://arxiv.org/abs/2310.02170
- **Evidence note:** Research preprint; reported benchmark gains are task- and benchmark-specific.

### SRC-004 — Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks
- **Authors:** Adam Fourney et al.
- **Publisher:** Microsoft Research, 2024
- **Use:** Orchestrator-led planning, progress tracking, specialist delegation, and replanning/recovery.
- **URL:** https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/
- **Evidence note:** A useful reference for controlled orchestration and recovery; its specialist roster is not the same as an open-ended system that discovers real human experts.

### SRC-005 — GPTSwarm: Language Agents as Optimizable Graphs
- **Authors:** Mingchen Zhuge et al.
- **Venue:** ICML 2024, Proceedings of Machine Learning Research 235
- **Use:** Models agent systems as computational graphs and optimizes prompts and connections between operations/agents.
- **URL:** https://proceedings.mlr.press/v235/zhuge24a.html
- **Evidence note:** Peer-reviewed conference proceedings; does not by itself solve verified real-expert knowledge acquisition.

### SRC-006 — MetaCogAgent: A Metacognitive Multi-Agent LLM Framework with Self-Aware Task Delegation
- **Authors:** Chenyu Wang, Yang Shu
- **Date:** 17 May 2026
- **Use:** Proposes capability self-assessment, adaptive delegation, and capability-boundary updates from feedback.
- **URL:** https://arxiv.org/abs/2605.17292
- **Evidence note:** 2026 arXiv preprint. Its reported benchmark numbers are author-reported and require independent replication before being treated as established performance.

## 7. Current synthesis (not a final architecture)

The research target can provisionally be decomposed into this loop:

1. Interpret the task and its constraints.
2. Identify required capabilities, knowledge, and evidence types.
3. Discover candidate human-expert dossiers, AI workers/models, tools, and validation resources as distinct categories.
4. Verify candidate relevance and evidence quality.
5. Compose a task-specific team and choose a coordination topology.
6. Execute with explicit shared state and traceable assignments.
7. Monitor progress, uncertainty, conflicts, and capability mismatch.
8. Reassign, recruit, restructure, or stop when justified.
9. Validate the result independently where possible.
10. Record outcomes and update capability profiles only from measured evidence.

This is a research hypothesis to test and refine, not an approved implementation specification.

## 8. First critical distinction to preserve

Do not collapse these four resource types into one:

- **Human-expert knowledge source:** traceable knowledge derived from a real person's public work.
- **AI worker/agent:** an executable model-driven process that performs a task.
- **Tool:** software or an external capability used by a worker.
- **Validation instrument:** a benchmark, test, measurement, dataset, or independent reviewer.

Confusing these resource types would create false claims about who or what performed the work and weaken the system's evidence trail.
