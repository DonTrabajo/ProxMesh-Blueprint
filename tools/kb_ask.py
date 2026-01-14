"""Demo kb_ask wrapper."""

from __future__ import annotations

import argparse
from tools import kb_query


def ask(question: str, demo: bool = True) -> str:
    if not demo:
        raise RuntimeError("Private KB integration is not included in the public blueprint.")
    results = kb_query.query(question)
    top = results[0] if results else {"answer": "No results."}
    return top.get("answer", "No results.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ask the demo KB")
    parser.add_argument("question", help="Question to ask")
    parser.add_argument("--demo", action="store_true", default=True, help="Use mock KB")
    args = parser.parse_args(argv)

    print(ask(args.question, demo=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())