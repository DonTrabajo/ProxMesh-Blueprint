# Architecture

This blueprint provides a public-safe view of a local-first, multi-agent research mesh.

Components:
- tools.demo: entrypoint for a minimal demo
- tools.kb_ask: demo-mode query wrapper (no private KB)
- tools.kb_query: reads a local mock dataset
- nextgen-mesh/ProxOffensive-LocalMesh: reference skeleton for orchestration

Data flow:
1) User asks a question via tools.demo
2) tools.kb_ask runs in demo mode
3) tools.kb_query loads examples/mock_kb/index.json
4) A small response is returned

Repository layout:
- README.md: overview and quickstart
- docs/: public-safe documentation
- tools/: demo tooling
- examples/mock_kb/: mock dataset
- nextgen-mesh/: orchestration skeleton