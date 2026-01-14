"""Run a simple preflight demo."""

from __future__ import annotations

from tools import demo


def main() -> int:
    return demo.main(["--question", "What is this project?"])


if __name__ == "__main__":
    raise SystemExit(main())