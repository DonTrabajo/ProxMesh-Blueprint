# OPSEC Sanitization Rules

The blueprint is sanitized using these rules:
- Replace local-only hostname suffixes with `HOSTNAME_PLACEHOLDER`.
- Replace any occurrence of internal usernames with `USERNAME_PLACEHOLDER`.
- Replace absolute paths with `/path/to/workspace` or `C:\path\to\workspace`.
- Replace any IPv4 address with RFC5737 examples (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`).
- Replace any detected API keys or tokens with `REDACTED_TOKEN`.

These replacements are applied across text files to keep the public blueprint safe.
Enforcement lives in `scripts/opsec_scan.py`.
