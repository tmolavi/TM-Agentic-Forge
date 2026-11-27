# Installation & Non-Destructive Setup

## Prerequisites
- Python 3.10 or newer
- `pytest` (for running the test suite)
- Optional: `tm-second-brain` (`tm-brain` CLI) for live vault persistence

## Local Installation

```bash
git clone https://github.com/tmolavi/TM-Agentic-Forge.git
cd TM-Agentic-Forge

# Editable install (optional; works directly via python3 -m tm_forge)
python3 -m pip install -e . --no-build-isolation
```

## Verification

```bash
python3 -m pytest -v
python3 -m tm_forge eval
```

`TM-Agentic-Forge` never modifies existing Hamzad, Hermes, or `tm-second-brain` production files during installation.
