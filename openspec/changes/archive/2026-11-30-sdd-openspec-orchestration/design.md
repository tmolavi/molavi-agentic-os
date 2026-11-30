# Design

## Context

Molavi Agentic OS already includes adapters for local file systems, memory vaults (TM Second Brain), LLM routing, and task orchestration. Agents operate under the Prime Directive: "Understand before you change. Inspect before you ask." Adding OpenSpec as a first-class adapter bridges human-readable Markdown specifications with programmatic agent gating.

## Goals / Non-Goals

**Goals:**
- Provide a lightweight, zero-external-dependency Python adapter `OpenSpecAdapter` in `molavi_agentic_os.adapters.openspec`.
- Parse `.openspec.yaml`, `proposal.md`, `specs/**/*.spec.md`, `design.md`, and `tasks.md`.
- Validate that change requirements match expected schemas and that no unauthorized tasks are executed.
- Integrate directly with `ForemanVerifier` to enforce "No Code Without Spec" and "Zero Broken Constraints".

**Non-Goals:**
- Reimplementing the Node.js OpenSpec CLI in Python. The adapter wraps, inspects, and interfaces with the CLI and its file artifacts.
- Modifying existing core scheduler or agent execution loop.

## Decisions

- **Decision 1**: Pure-Python parser for `openspec/` directories to maintain zero external dependencies and work even when Node.js is not present in runtime environments.
- **Decision 2**: Dual execution mode: Direct file inspection for fast offline checks, plus optional CLI invocation (`openspec validate`, `openspec archive`) when the CLI is present on PATH.
- **Decision 3**: Integration with `molavi_agentic_os.core.foreman` as a dedicated SDD validation check.

## Risks / Trade-offs

- **Risk**: OpenSpec specification format changes in future major releases.
- **Mitigation**: Standardized parsing adhering to OpenSpec 2.x spec-driven schema conventions with backwards compatibility fallback.
