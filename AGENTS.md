# AGENTS.md — Agent Collaboration & SDD Guidance

Welcome, AI Agent. This repository operates under strict **Spec-Driven Development (SDD)** with [OpenSpec](https://github.com/Fission-AI/OpenSpec).

---

## 1. Prime Directive

> **"Understand before you change. Inspect before you ask. Never code without a specification."**

Before modifying any file in this repository:
1. Inspect `openspec/specs/` to understand baseline capabilities.
2. Check `openspec/changes/` for active changes.
3. If introducing or modifying features, propose a change using OpenSpec:
   ```bash
   openspec new change <change-name>
   ```
4. Only implement tasks declared in `tasks.md`.

---

## 2. SDD Execution Protocol

1. **Discovery**: Read `ARCHITECTURE.md`, `SYSTEM_ARCHITECTURE.md`, `SDD-GUIDE.md`, and `OPENSPEC-GUIDE.md`.
2. **Specification First**: Fill `proposal.md`, `specs/`, `design.md`, and `tasks.md`.
3. **Validation**: Run `openspec validate <change-name>` before any code edit.
4. **TDD Implementation**: Write tests first, implement minimal code, maintain 100% test pass rate.
5. **Quality Verification**: Verify Foreman compliance and archive the change when complete.

---

## 3. Testing Standard

```bash
python3 -m pytest tests/ -v
openspec doctor
```
Zero test regressions are tolerated.
