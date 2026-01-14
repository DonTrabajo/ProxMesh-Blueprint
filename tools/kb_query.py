"""Demo KB query implementation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _load_mock_kb() -> list[dict[str, Any]]:
    repo_root = Path(__file__).resolve().parents[1]
    data_path = repo_root / "examples" / "mock_kb" / "index.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    return data.get("entries", [])


def query(question: str) -> list[dict[str, Any]]:
    entries = _load_mock_kb()
    q = question.lower()
    results: list[dict[str, Any]] = []
    for entry in entries:
        text = f"{entry.get('question', '')} {entry.get('answer', '')}".lower()
        score = sum(1 for token in q.split() if token in text)
        if score:
            results.append({
                "id": entry.get("id"),
                "answer": entry.get("answer"),
                "score": score,
                "source": "mock_kb",
            })
    if not results and entries:
        entry = entries[0]
        results.append({
            "id": entry.get("id"),
            "answer": entry.get("answer"),
            "score": 0,
            "source": "mock_kb",
        })
    return sorted(results, key=lambda item: item["score"], reverse=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Query the mock KB dataset")
    parser.add_argument("question", help="Question to ask")
    args = parser.parse_args(argv)

    results = query(args.question)
    print(json.dumps({"results": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())