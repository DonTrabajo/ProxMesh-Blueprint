# Prox Mesh Blueprint (Public-Safe)

This is a **public-safe blueprint**, not a production system. It documents a
local-first multi-agent lab at a high level and ships a minimal demo that runs
without any private KBs or internal infrastructure.

What is intentionally excluded (OPSEC):
- logs, state files, and internal hostnames
- absolute host paths and internal filesystem layouts
- non-sample IPs and target references
- credentials, tokens, or secrets

Quickstart (Windows, PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m tools.demo --question "What is this project?"
```

Quickstart (macOS/Linux, bash):
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m tools.demo --question "What is this project?"
```

Demo command:
```bash
python -m tools.demo --question "What is this project?"
```

Repo structure:
- `docs/` public-safe architecture and security notes
- `tools/` demo tooling
- `examples/mock_kb/` mock KB dataset
- `scripts/` preflight and OPSEC scanning

Docs:
- `docs/ARCHITECTURE.md`
- `docs/SECURITY.md`
