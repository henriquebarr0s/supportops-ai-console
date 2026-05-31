import json
from pathlib import Path
from typing import Any


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "knowledge_base.json"


def load_knowledge_base() -> dict[str, list[dict[str, Any]]]:
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def search_knowledge_base(query: str, category: str) -> list[dict[str, Any]]:
    base = load_knowledge_base()
    category_map = {"BUG": "bugs", "QUESTION": "questions", "FEATURE": "features"}
    bucket = base.get(category_map.get(category, ""), [])
    terms = [term for term in query.lower().replace("/", " ").split() if len(term) > 3]

    scored = []
    for item in bucket:
        haystack = json.dumps(item, ensure_ascii=False).lower()
        score = sum(1 for term in terms if term in haystack)
        if score:
            scored.append({"score": score, **item})

    return sorted(scored, key=lambda row: row["score"], reverse=True)[:3]
