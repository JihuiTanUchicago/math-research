# Round 815: validate the nu_ind ILP of r814_ess.py against the brute-force definition on random degree-2 supports
# (every value in at most two cells, no two cells agreeing in two coordinates), and on R136 gadgets.
import random, itertools, sys
from r814_ess import nu_ind
def brute(H):
    best = 0
    for k in range(1, len(H) + 1):
        found = False
        for S in itertools.combinations(H, k):
            if any(len({x[t] for x in S}) < k for t in range(3)): continue
            A = [{x[t] for x in S} for t in range(3)]
            if any(x not in S and all(x[t] in A[t] for t in range(3)) for x in H): continue
            found = True; break
        if not found: break
        best = k
    return best
def brute_full(H):  # no monotonicity assumption
    best = 0
    for k in range(1, len(H) + 1):
        for S in itertools.combinations(H, k):
            if any(len({x[t] for x in S}) < k for t in range(3)): continue
            A = [{x[t] for x in S} for t in range(3)]
            if any(x not in S and all(x[t] in A[t] for t in range(3)) for x in H): continue
            best = k; break
    return best
rng = random.Random(815); bad = 0; tot = 0
while tot < 300:
    n = rng.randint(3, 10); nv = rng.randint(3, 8); H = []
    cnt = {}
    for _ in range(40):
        c = tuple(rng.randrange(nv) for _ in range(3))
        if any(cnt.get((f, c[f]), 0) >= 2 for f in range(3)): continue
        if any(sum(c[f] == d[f] for f in range(3)) >= 2 for d in H): continue
        H.append(c)
        for f in range(3): cnt[(f, c[f])] = cnt.get((f, c[f]), 0) + 1
        if len(H) == n: break
    if len(H) < 3: continue
    tot += 1; a, b = nu_ind(H), brute_full(H)
    if a != b: bad += 1; print('MISMATCH', H, a, b)
print('random supports', tot, 'mismatches', bad)
