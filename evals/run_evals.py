import json
from pathlib import Path

from backend.orchestrator import SupportOrchestrator
from backend.schemas import TicketIn


GOLDEN_SET = Path(__file__).with_name("golden_set.json")


def main():
    orchestrator = SupportOrchestrator()
    cases = json.loads(GOLDEN_SET.read_text(encoding="utf-8"))
    failures = []

    for case in cases:
        result = orchestrator.process(
            TicketIn(customer=case["customer"], body=case["body"], product="PlatformAnalytics Pro")
        )
        status_ok = result.status == case["expected_status"]
        category_ok = result.category == case["expected_category"]

        print(f"{case['name']}: status={result.status} category={result.category}")
        if not status_ok or not category_ok:
            failures.append(
                {
                    "name": case["name"],
                    "expected": {
                        "status": case["expected_status"],
                        "category": case["expected_category"],
                    },
                    "actual": {
                        "status": result.status,
                        "category": result.category,
                    },
                }
            )

    if failures:
        print(json.dumps({"failures": failures}, indent=2))
        raise SystemExit(1)

    print("All evals passed.")


if __name__ == "__main__":
    main()
