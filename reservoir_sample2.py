#!/usr/bin/env python3
"""reservoir_sample2 - Reservoir sampling for streaming data."""
import sys,random
def reservoir_sample(stream,k):
    reservoir=[];
    for i,item in enumerate(stream):
        if i<k:reservoir.append(item)
        else:
            j=random.randint(0,i)
            if j<k:reservoir[j]=item
    return reservoir
def weighted_reservoir(stream,k):
    reservoir=[];weights=[]
    for i,(item,weight) in enumerate(stream):
        if i<k:reservoir.append(item);weights.append(weight)
        else:
            total_w=sum(weights);p=weight/(total_w+weight)
            if random.random()<p:
                j=random.randint(0,k-1);reservoir[j]=item;weights[j]=weight
    return reservoir
if __name__=="__main__":
    random.seed(42);n=1000000;k=10
    sample=reservoir_sample(range(n),k)
    print(f"Reservoir sample of {k} from {n}: {sample}")
    from collections import Counter
    counts=Counter();trials=10000
    for _ in range(trials):
        s=reservoir_sample(range(100),5)
        for x in s:counts[x]+=1
    expected=trials*5/100;print(f"\nUniformity check (expected ~{expected:.0f} per item):")
    print(f"  min={min(counts.values())} max={max(counts.values())} mean={sum(counts.values())/len(counts):.1f}")
