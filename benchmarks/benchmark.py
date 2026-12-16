"""Measure the current engine on a synthetic workload with the standard library."""
import copy
import json
from pathlib import Path
from statistics import median
import platform
import sys
from time import perf_counter

CORE = Path(__file__).resolve().parents[1] / "core"
sys.path.insert(0, str(CORE))
from engine import analyze_with_gate, direct_gate, knowledge_snapshot, md


def median_ms(call):
    samples = []
    for _ in range(7):
        start = perf_counter()
        call()
        samples.append((perf_counter() - start) * 1000)
    return round(median(samples), 3)


def main():
    example = json.loads((CORE / "example.json").read_text(encoding="utf-8"))
    base = next(problem for problem in example["problems"] if problem.get("dilemma"))
    data = {"scope": "Synthetic benchmark", "problems": []}
    for i in range(4000):
        problem = copy.deepcopy(base)
        problem["id"] = f"synthetic-{i}"
        data["problems"].append(problem)
    knowledge = knowledge_snapshot(data)
    gate = direct_gate(knowledge)
    result = analyze_with_gate(data, gate)
    print(json.dumps({
        "version": "v0.3.1",
        "python": platform.python_version(),
        "os": platform.system(),
        "cases": len(data["problems"]),
        "repetitions": 7,
        "direct_gate_ms": median_ms(lambda: direct_gate(knowledge)),
        "gated_analysis_ms": median_ms(lambda: analyze_with_gate(data, gate)),
        "markdown_en_ms": median_ms(lambda: md(result, "en")),
        "markdown_ar_ms": median_ms(lambda: md(result, "ar")),
    }, indent=2))


if __name__ == "__main__":
    main()
