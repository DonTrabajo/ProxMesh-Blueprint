"""Public-safe demo entrypoint."""

from __future__ import annotations

import argparse
from tools import kb_ask


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the public-safe demo")
    parser.add_argument("--question", required=True, help="Question to ask")
    args = parser.parse_args(argv)

    response = kb_ask.ask(args.question, demo=True)
    print(response)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())