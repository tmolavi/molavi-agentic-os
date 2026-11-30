# OpenSpec Manual & Command Reference
## Molavi Agentic OS & Hamzad Ecosystem

This guide details command-line and agent skill usage for [OpenSpec](https://github.com/Fission-AI/OpenSpec) across the Molavi ecosystem.

---

## 1. Installation & Environment Verification

### CLI Installation
```bash
# Package manager (Linux / macOS):
npm install -g @fission-ai/openspec@latest

# Standalone binary (no Node.js required):
curl -fsSL https://openspec.dev/cli/install.sh | sh
```

### Verification
```bash
openspec --version
# Output: 2.2.0 (or newer)
```

---

## 2. Core Commands

| Command | Purpose |
|---|---|
| `openspec init` | Initialize OpenSpec in the current project or globally (`--scope global`) |
| `openspec new change <name>` | Create a new change proposal directory |
| `openspec status [--change <name>]` | Show artifact completion progress (0/4 -> 4/4) |
| `openspec validate [name]` | Validate structure of changes and specs against schema |
| `openspec list` | List active in-flight changes |
| `openspec list --specs` | List baseline specifications and requirement counts |
| `openspec archive <name> [--yes]` | Promote spec deltas to baseline and move change to archive |
| `openspec doctor` | Diagnose repository relationship health |
| `openspec view` | Launch interactive terminal / web dashboard |

---

## 3. Agent Skills & Slash Commands

When working with Antigravity or Hermes Agent, the following skills are available:

### `/openspec-explore`
Explore an idea before proposing changes. The agent evaluates codebase architecture, weighs technical options, and identifies constraints without writing code.

### `/openspec-propose <name>`
Scaffolds a new change proposal with `proposal.md`, `specs/`, `design.md`, and `tasks.md`.

### `/openspec-apply-change`
Guides the agent through executing tasks sequentially from `tasks.md`, updating task status as tests pass.

### `/openspec-update-change`
Updates an in-flight proposal when new requirements or constraints emerge during development.

### `/openspec-sync-specs`
Ensures baseline specifications under `openspec/specs/` accurately reflect current system capabilities.

### `/openspec-archive-change`
Merges the change requirements into baseline specs and archives the change directory.

---

## 4. Multi-Agent Coordination via OpenSpec

In the Molavi Agentic OS:
1. **Human / Lead Agent**: Initiates change via `/openspec-propose`.
2. **Architecture Reviewer (Doubt-Driven)**: Inspects `design.md` for non-goals and security boundaries.
3. **Coding Agent (Antigravity / Hermes)**: Implements tasks according to `tasks.md`.
4. **Verification Gate (Foreman)**: Evaluates `OpenSpecAdapter.verify_sdd_gate(change_name, enforce_tasks_done=True)`.
5. **Release Manager**: Archives change and commits to git.
