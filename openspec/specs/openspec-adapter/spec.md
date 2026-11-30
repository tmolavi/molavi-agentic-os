# openspec-adapter Specification

## Purpose

The OpenSpec adapter bridges OpenSpec specifications with the Molavi Agentic OS Foreman verification gate, allowing agents to validate changes, parse tasks, and enforce SDD constraints before code execution.

## Requirements

### Requirement: OpenSpec Change Discovery and Parsing
The system SHALL discover and parse active OpenSpec changes, extracting their metadata, status, proposal, specs, design, and checklist tasks from the file system.

#### Scenario: Parse an existing change directory
- **WHEN** an agent requests the state of a change by its identifier
- **THEN** the adapter returns a structured summary with the change name, schema, completion state, and task list

### Requirement: OpenSpec Verification Gate Enforcement
The system SHALL evaluate whether all tasks in an OpenSpec change are satisfied and compliant prior to allowing the Foreman verification gate to pass.

#### Scenario: Tasks incomplete blocks verification
- **WHEN** an agent triggers verification on a change with incomplete tasks
- **THEN** the verification gate fails with an explicit list of pending tasks and a blocking reason

#### Scenario: All tasks complete allows verification pass
- **WHEN** all tasks in the change are marked complete `[x]`
- **THEN** the verification gate passes and marks the change ready for archiving
