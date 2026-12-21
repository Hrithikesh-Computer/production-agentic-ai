"""Small deterministic microbenchmark; not a production SLO measurement."""
from __future__ import annotations

import argparse
import json
import statistics
import time

from four_pillar_demo import run_demo


def percentile(values: list[float], quantile: float) -> float:
    ordered = sorted(values)
    if not ordered:
        return 0.0
    index = max(0, min(len(ordered) - 1, round((len(ordered) - 1) * quantile)))
    return round(ordered[index], 3)


def run_benchmark(iterations: int) -> dict:
    if iterations < 1 or iterations > 10000:
        raise ValueError("iterations must be between 1 and 10000")
    samples = []
    failures = 0
    for _ in range(iterations):
        started = time.perf_counter()
        try:
            result = run_demo()
            if result["execution"] != "not_executed":
                failures += 1
        except Exception:
            failures += 1
        samples.append((time.perf_counter() - started) * 1000)
    return {
        "kind": "local_deterministic_microbenchmark",
        "iterations": iterations,
        "failures": failures,
        "failure_rate": failures / iterations,
        "latency_ms": {
            "p50": percentile(samples, 0.50),
            "p95": percentile(samples, 0.95),
            "p99": percentile(samples, 0.99),
            "mean": round(statistics.fmean(samples), 3),
        },
        "limitations": [
            "No network, live model, database persistence, or production collector.",
            "Results depend on the local machine and Python runtime.",
            "Not a service-level objective or provider latency benchmark.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iterations", type=int, default=100)
    args = parser.parse_args()
    print(json.dumps(run_benchmark(args.iterations), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
