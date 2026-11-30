# Spec-Driven Development (SDD) Guide
## Molavi & Hamzad Ecosystem Architecture Standard

> **Prime Directive**: *No code without specification. No task without explicit constraints. No implementation without automated verification.*

---

## 1. What is Spec-Driven Development (SDD)?

In autonomous agentic software engineering, allowing AI coding assistants to generate code directly from informal user chat prompts frequently leads to:
- **Scope Creep & Drift**: Undocumented feature additions and unrequested refactorings.
- **Hidden Assumptions**: Unverified schema migrations, missing environment dependencies, or incorrect API contracts.
- **Validation Gaps**: Lack of measurable acceptance scenarios prior to implementation.

**Spec-Driven Development (SDD)** flips this dynamic:
1. **Explore & Define**: Clarify intent, identify constraints, and shape the boundaries before code generation.
2. **Specify**: Generate machine-verifiable requirements and concrete BDD scenarios (`WHEN ... THEN ...`).
3. **Design & Plan**: Document technical decisions, non-goals, and atomic task breakdowns.
4. **Implement**: Coding agents execute tasks strictly confined to the approved specification.
5. **Verify & Archive**: Enforce Foreman verification gates and update baseline specifications.

---

## 2. The Molavi SDD Architecture

```mermaid
graph TD
    User([Developer / Human Lead]) -->|Intent / Problem| Explore[OpenSpec Explore]
    Explore -->|Shaped Boundary| Propose[OpenSpec Proposal & Spec Delta]
    Propose --> Gate1{Foreman Pre-Flight Gate}
    Gate1 -->|Approved| Tasks[Atomic Task Checklist]
    Tasks --> Agents[Coding Agents: Antigravity / Hermes]
    Agents --> TDD[Automated Test Verification]
    TDD --> Gate2{Foreman Quality Sign-off}
    Gate2 -->|All Pass| Archive[OpenSpec Archive & Spec Promotion]
    Archive --> Production[Canonical Release & Git Push]
```

### Responsibility Breakdown
- **OpenSpec (Fission-AI)**: Canonical Specification & Change Management engine.
- **Antigravity IDE**: Interactive agentic pair programmer executing atomic task items.
- **Hermes Agent (Hamzad Core / Finland)**: Autonomous background agent executing tasks and managing operational workflows.
- **Foreman Verification Gate**: Automated validator ensuring zero broken constraints and complete test passing.
- **Git & GitHub**: Distributed, immutable version control for specs, changes, and code.

---

## 3. Directory Layout Standard

Every compliant repository in the Molavi ecosystem adopts the following standard:

```text
├── .agents/
│   └── skills/                  # Cross-agent tools & skill definitions
├── .hermes/
│   └── skills/                  # Hermes Agent skill symlinks
├── openspec/
│   ├── config.yaml              # OpenSpec configuration & schema bindings
│   ├── specs/                   # Baseline system specifications (how the system behaves today)
│   │   └── <capability>/
│   │       └── spec.md
│   └── changes/                 # In-flight change proposals
│       ├── <change-name>/
│       │   ├── .openspec.yaml
│       │   ├── proposal.md      # Motivation, what changes, capabilities
│       │   ├── specs/           # Delta requirements & scenarios
│       │   ├── design.md        # Technical approach, goals, non-goals
│       │   └── tasks.md         # Atomic implementation checklist
│       └── archive/             # Completed & promoted change history
```

---

## 4. Lifecycle Stages of a Change

### Stage 1: Proposal & Specification
Create a new proposal using the OpenSpec CLI or skill:
```bash
openspec new change <change-name>
# or using agent skill:
/openspec-propose <feature-description>
```

Fill the 4 core artifacts:
1. `proposal.md`: Why, What Changes, Capabilities, Impact.
2. `specs/<capability>/spec.md`: Concrete `ADDED` or `MODIFIED` requirements with `WHEN / THEN` scenarios.
3. `design.md`: Context, Goals, Non-Goals, Decisions, Trade-offs.
4. `tasks.md`: Numbered checklist (`- [ ] 1.1 ...`).

### Stage 2: Validation
```bash
openspec validate <change-name>
openspec status --change <change-name>
```

### Stage 3: Implementation (TDD First)
1. Write unit / integration tests covering the new scenarios.
2. Run tests to confirm initial failure or baseline.
3. Implement minimal code changes to pass tests.
4. Mark task checkboxes `- [x]` as completed.

### Stage 4: Verification & Archival
```bash
openspec archive <change-name> --yes
```
This updates `openspec/specs/` with the new capability requirements and archives the change under `openspec/changes/archive/`.

---

## 5. Ecosystem Governance Rules
- **Rule 1: No Unspecified Modifications**: Edits to files outside the declared change scope are rejected by the Foreman gate.
- **Rule 2: Environment Independence**: Configuration or scripts must never assume Finland and Production are identical.
- **Rule 3: Clean Separation of Secrets**: Never store credentials or API keys inside OpenSpec artifacts.
