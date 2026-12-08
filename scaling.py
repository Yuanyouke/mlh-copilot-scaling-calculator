#!/usr/bin/env python3
"""Compute parallel speedup and efficiency from execution times."""

import argparse
import math


def calculate(baseline_seconds, parallel_seconds, workers, baseline_workers=1):
    """Return (speedup, efficiency_percent), relative to baseline worker count."""
    for name, value in (("baseline time", baseline_seconds),
                        ("parallel time", parallel_seconds)):
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be finite and greater than zero")
    for name, value in (("workers", workers),
                        ("baseline workers", baseline_workers)):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")
    if workers < baseline_workers:
        raise ValueError("workers must be at least the baseline worker count")

    speedup = baseline_seconds / parallel_seconds
    efficiency = speedup / (workers / baseline_workers) * 100
    if not math.isfinite(speedup) or not math.isfinite(efficiency):
        raise ValueError("runtime ratio is too large to represent")
    return speedup, efficiency


def main():
    parser = argparse.ArgumentParser(
        description="Compute parallel speedup and efficiency from execution times."
    )
    parser.add_argument("baseline_seconds", type=float, help="baseline runtime in seconds")
    parser.add_argument("parallel_seconds", type=float, help="parallel runtime in seconds")
    parser.add_argument("workers", type=int, help="number of parallel workers")
    parser.add_argument(
        "--baseline-workers", type=int, default=1,
        help="workers used for the baseline (default: 1)",
    )
    args = parser.parse_args()

    try:
        speedup, efficiency = calculate(
            args.baseline_seconds, args.parallel_seconds,
            args.workers, args.baseline_workers,
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"Speedup: {speedup:.3f}x")
    print(f"Efficiency: {efficiency:.1f}%")


if __name__ == "__main__":
    main()
