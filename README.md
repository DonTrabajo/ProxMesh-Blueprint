# Prox Mesh Blueprint (Public-Safe)

This repository is a public-safe blueprint of the multi-agent lab. It focuses on architecture and a minimal demo that runs without any private KB or internal infrastructure.

What is included:
- Architecture and data flow documentation
- A local mock KB and demo mode for kb_ask/kb_query
- A minimal demo command you can run locally

What is excluded:
- Logs, state files, internal hostnames, absolute paths, and non-sample IPs
- Private KB bindings and internal automation endpoints

Quickstart:

  python -m tools.demo --question "What is this project?"

ASCII architecture overview:

  [User]
     |
     v
  tools.demo
     |
     v
  tools.kb_ask (demo)
     |
     v
  tools.kb_query ----> examples/mock_kb/index.json
     |
     v
  Output

See docs/ARCHITECTURE.md for details.