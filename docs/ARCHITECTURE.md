# Architecture

This blueprint is a public-safe, minimal slice of a local-first multi-agent lab.
It focuses on a reproducible demo and documents how the pieces connect without
exposing any internal infrastructure.

Components:
- `tools/demo.py`: demo entrypoint
- `tools/kb_ask.py`: demo-only wrapper for KB queries
- `tools/kb_query.py`: reads a local mock dataset
- `examples/mock_kb/index.json`: mock KB content

Data flow:
1) User runs the demo command
2) `tools.kb_ask` routes to demo mode
3) `tools.kb_query` loads the mock dataset
4) A short response is printed

Repository layout:
- `README.md`: overview and quickstart
- `docs/`: public-safe documentation
- `tools/`: demo tooling
- `examples/mock_kb/`: mock dataset
- `scripts/`: preflight and OPSEC scanning
