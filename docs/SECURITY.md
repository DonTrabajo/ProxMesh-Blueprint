# Security

This public blueprint intentionally excludes any OPSEC-sensitive or internal material.

Excluded by design:
- logs/ and state/ artifacts
- internal hostnames and private KB bindings
- absolute host paths and internal filesystem layouts
- non-sample IP addresses and target references
- real credentials, tokens, or secrets

Safety gates:
- `scripts/opsec_scan.py` enforces hostname, path, IP, and secret-pattern rules.
- CI runs the scan on every push and pull request.

If you need the private lab implementation, keep it in a private repository and never publish logs or state files.
