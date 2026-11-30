# Development Guide: Molavi Agentic OS

## 1. Setup & Requirements

- Python 3.10+ (tested up to 3.14)
- Node.js 22.20+ (for OpenSpec CLI)
- Git & OpenSpec 2.2.0+

```bash
# Clone repository
git clone https://github.com/tmolavi/molavi-agentic-os.git
cd molavi-agentic-os

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install in editable mode
pip install -e ".[dev]"

# Verify OpenSpec CLI
openspec --version
```

---

## 2. Testing & Verification

Run the complete test suite:
```bash
pytest -v
```

Run OpenSpec validation:
```bash
openspec doctor
openspec list
openspec list --specs
```

---

## 3. Contributing via SDD

Every feature or bugfix must follow the Spec-Driven Development cycle:
1. Review [SDD-GUIDE.md](SDD-GUIDE.md) and [OPENSPEC-GUIDE.md](OPENSPEC-GUIDE.md).
2. Create change proposal: `openspec new change <change-name>`.
3. Complete `proposal.md`, `specs/`, `design.md`, and `tasks.md`.
4. Validate proposal: `openspec validate <change-name>`.
5. Implement TDD tests and minimal code.
6. Verify and archive: `openspec archive <change-name> --yes`.
