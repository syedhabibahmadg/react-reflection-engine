import json
import re
from pathlib import Path

from engine import load_settings, run

ROOT = Path(__file__).parent


def score(case, answer, trace):
    attempts = [e for e in trace if e["action"] != "final"]
    good = [e for e in attempts if e["ok"]]
    expected = case.get("expected")
    if "city" in case:
        expected = None
        for event in good:
            if event["action"] == "weather" and event["result"]["city"].lower() == case["city"].lower():
                expected = event["result"]["temperature"] + case.get("offset", 0)
    numbers = re.findall(r"(?<![\w.])-?\d+(?:\.\d+)?", answer)
    correct = bool(numbers and expected is not None and abs(float(numbers[-1]) - expected) < 0.001
                   and [e["action"] for e in good] == case["actions"])
    recovered = any(not e["ok"] and any(next_e["ok"] and next_e["action"] == e["action"]
                    for next_e in attempts[i+1:]) for i, e in enumerate(attempts))
    return correct, len(good), len(attempts), recovered


if __name__ == "__main__":
    load_settings()
    cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8-sig"))
    correct = successes = attempts = recovered = challenges = 0
    for case in cases:
        print("\nQuestion:", case["question"], flush=True)
        try:
            answer, trace = run(case["question"], break_first=case.get("break_first", False),
                                show=lambda e: print(json.dumps(e), flush=True))
        except (OSError, ValueError, KeyError) as error:
            print("Run failed:", error)
            answer, trace = "", []
        passed, good, total, fixed = score(case, answer, trace)
        correct += passed
        successes += good
        attempts += total
        if case.get("break_first"):
            challenges += 1
            recovered += fixed and passed
        print("Passed:", passed)
    print(f"Response accuracy: {correct}/{len(cases)}")
    print(f"Successful tool execution: {successes}/{attempts}")
    print(f"Intentional error recovery with correct answer: {recovered}/{challenges}")
