# Architecture Overview: Molavi Agentic OS
## Ecosystem Specification & Verification Layer

This document describes the architectural layout of Molavi Agentic OS and its Spec-Driven Development (SDD) standard powered by OpenSpec.

For comprehensive component benchmarks and agent catalogs, see [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md).

---

## 1. High-Level Architectural Layers

```mermaid
graph TD
    subgraph Specification Layer [OpenSpec SDD Layer]
        Specs[Baseline Specs: openspec/specs/]
        Changes[In-Flight Changes: openspec/changes/]
        Config[OpenSpec Schema: spec-driven]
    end

    subgraph Orchestration Layer [Molavi Agentic OS Core]
        Foreman[Foreman Verification Gate]
        Adapter[OpenSpecAdapter]
        TaskQueue[TM TaskQueue Orchestrator]
        Router[TM Free Model Router]
    end

    subgraph Agent Execution Layer [Multi-Agent Roster]
        Antigravity[Antigravity IDE Agent]
        Hermes[Hermes Agent / Desktop]
        DevAgent[Developer Agent]
        Reviewer[Code Reviewer Agent]
    end

    subgraph State & Memory Layer [Persistence]
        SecondBrain[TM Second Brain SQLite Vault]
        Git[Git / GitHub Versioning]
    end

    Specification Layer --> Adapter
    Adapter --> Foreman
    Foreman --> TaskQueue
    TaskQueue --> Agent Execution Layer
    Agent Execution Layer --> State & Memory Layer
```

---

## 2. Key Components

### OpenSpec Specification Layer (`openspec/`)
- Maintains canonical specifications of system behavior.
- Manages proposal, design, and task checklists for any planned evolution.
- Enforces atomic requirement boundaries with BDD scenarios (`WHEN / THEN`).

### OpenSpec Adapter (`molavi_agentic_os.adapters.openspec`)
- Programmatic Python bridge between filesystem OpenSpec changes and OS execution pipelines.
- Implements structural validation and task completion verification.

### Foreman Verification Gate
- Enforces: *"It is not allowed to guess."*
- Requires that all tasks in `tasks.md` have physical test evidence before signoff.

### Memory & Persistence
- SQLite-backed [TM Second Brain](https://github.com/tmolavi/tm-second-brain) stores episodic memory, decisions, and telemetry.
- Git maintains immutable change history.
