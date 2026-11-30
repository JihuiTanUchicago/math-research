"""Prove a prefix noncanonical only when a smaller rotation is already forced."""
from collections import Counter
from itertools import product


def smaller_rotation(prefix):
    for shift in range(1,7):
        for i in range(14):
            j = 7*(i//7)+(i%7+shift)%7
            if i == j:
                continue
            if max(i,j) >= len(prefix) or prefix[j] > prefix[i]:
                break
            if prefix[j] < prefix[i]:
                return shift
    return None


if __name__ == "__main__":
    good=0
    counts=Counter()
    for w in product(range(4),repeat=7):
        canonical = all(w <= w[s:]+w[:s] for s in range(1,7))
        assert canonical == (smaller_rotation(w) is None)
        if canonical:
            good += 1
            for k in range(1,8):
                assert smaller_rotation(w[:k]) is None
            counts[w[:2]] += 1
    print("first-row parity words checked:",4**7)
    print("first-row canonical words:",good)
    print("feasible length-two prefixes:",len(counts))
    print("full two-row rotation orbits:",(4**14+6*4**2)//7)
