#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/RANK_GAP_DECODING.md (R005).
New angle (asked for by pass 1): instances whose minimum nonzero rank is
just above R = 16 t^2 + 8 t instead of maximal.  t = 1, R = 24: planted
A, B in n = 28 and n = 30 with rank A = rank B = 26 = R + 2 exactly (random
radicals, different for A and B) and rank(A + B) >= 26.  The algorithm
(pass-1 implementation, audits/scripts/audit_rank_gap_decoding.py, run on
the coordinates of Q only) must still return the planted lift.
Standard library only.  Seeded."""
import os, random, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "audit_rank_gap_decoding.py")).read()
src = src[:src.index("for seed_run in range(3)")]          # definitions only, no pass-1 runs
ns = {}
exec(compile(src, "audit_rank_gap_decoding.py", "exec"), ns)
rnd = random.Random(2026121802)
rank, madd, bits = ns["rank"], ns["madd"], ns["bits"]

def low_rank_form(n, k):
    """M N M^T with N nondegenerate alternating k x k and M of rank k: rank exactly k"""
    while True:
        N = [0] * k
        for a in range(k):
            for b in range(a + 1, k):
                if rnd.random() < 0.5: N[a] |= 1 << b; N[b] |= 1 << a
        if rank(N) == k: break
    while True:
        M = [rnd.randrange(1 << k) for _ in range(n)]
        if rank(M) == k: break
    A = [0] * n
    for i in range(n):
        v = 0
        for j in bits(M[i]): v ^= N[j]
        for j in range(n):
            if bin(v & M[j]).count("1") & 1: A[i] |= 1 << j
    assert all(A[i] >> i & 1 == 0 for i in range(n)) and rank(A) == k
    return A

ranks_seen = []
def planted_tight(t, n):
    assert t == 1
    while True:
        A, B = low_rank_form(n, 26), low_rank_form(n, 26)
        rs = (rank(A), rank(B), rank(madd(A, B)))
        if min(rs) >= 26:
            ranks_seen.append(rs); return [A, B]
ns["planted"] = planted_tight
for n in (28, 30, 30):
    ns["run"](1, n)
    print(f"  ranks of A, B, A + B: {ranks_seen[-1]}")
assert all(min(r) == 26 for r in ranks_seen)
print("ALL CHECKS PASSED")
