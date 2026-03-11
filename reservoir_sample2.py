#!/usr/bin/env python3
"""reservoir_sample2 — Reservoir sampling for streaming data. Zero deps."""
import random

def reservoir_sample(stream, k):
    reservoir = []
    for i, item in enumerate(stream):
        if i < k:
            reservoir.append(item)
        else:
            j = random.randint(0, i)
            if j < k:
                reservoir[j] = item
    return reservoir

def weighted_reservoir(stream, k):
    """A-Res algorithm for weighted reservoir sampling."""
    import math
    reservoir = []
    for item, weight in stream:
        key = random.random() ** (1.0 / weight) if weight > 0 else 0
        if len(reservoir) < k:
            reservoir.append((key, item))
            reservoir.sort()
        elif key > reservoir[0][0]:
            reservoir[0] = (key, item)
            reservoir.sort()
    return [item for _, item in reservoir]

def main():
    random.seed(42)
    # Basic reservoir sampling
    stream = range(1000)
    sample = reservoir_sample(stream, 10)
    print(f"Reservoir sample (k=10 from 1000): {sorted(sample)}")

    # Verify uniformity
    counts = [0] * 100
    for _ in range(10000):
        for idx in reservoir_sample(range(100), 5):
            counts[idx] += 1
    mn, mx = min(counts), max(counts)
    print(f"Uniformity (10K trials, k=5, n=100): min={mn} max={mx} ratio={mx/mn:.2f}")

    # Weighted
    items = [("common", 1), ("rare", 0.1), ("epic", 0.01), ("legendary", 0.001)]
    stream_w = items * 100
    sample_w = weighted_reservoir(iter(stream_w), 3)
    print(f"Weighted sample: {sample_w}")

if __name__ == "__main__":
    main()
