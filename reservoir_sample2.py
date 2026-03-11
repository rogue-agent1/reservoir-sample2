#!/usr/bin/env python3
"""Reservoir Sampling — Algorithm R, L, and weighted sampling."""
import random, math
def reservoir_r(stream, k):
    reservoir = []; 
    for i, item in enumerate(stream):
        if i < k: reservoir.append(item)
        else:
            j = random.randint(0, i)
            if j < k: reservoir[j] = item
    return reservoir
def reservoir_l(stream, k):
    it = iter(stream); reservoir = [next(it) for _ in range(k)]
    w = math.exp(math.log(random.random()) / k); i = k
    try:
        while True:
            skip = int(math.log(random.random()) / math.log(1 - w))
            for _ in range(skip + 1): item = next(it); i += 1
            reservoir[random.randint(0, k-1)] = item
            w *= math.exp(math.log(random.random()) / k)
    except StopIteration: pass
    return reservoir
def weighted_sample(items_weights, k):
    reservoir = []; keys = []
    for i, (item, w) in enumerate(items_weights):
        key = random.random() ** (1.0 / w) if w > 0 else 0
        if len(reservoir) < k:
            reservoir.append(item); keys.append(key)
        elif key > min(keys):
            idx = keys.index(min(keys))
            reservoir[idx] = item; keys[idx] = key
    return reservoir
if __name__ == "__main__":
    random.seed(42)
    data = list(range(1000))
    sample = reservoir_r(data, 10)
    print(f"Algorithm R (k=10): {sorted(sample)}")
    sample_l = reservoir_l(iter(range(1000)), 10)
    print(f"Algorithm L (k=10): {sorted(sample_l)}")
    weighted = weighted_sample([(f"item-{i}", i+1) for i in range(20)], 5)
    print(f"Weighted (k=5): {weighted}")
