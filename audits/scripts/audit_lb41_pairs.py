#!/usr/bin/env python3
"""Audit run 46: the uniqueness claim inside LB41 (R034_TWO_ROW_COMPATIBILITY_02.md).
Rows 0 and 1 of the code T_a = sum_b y_b z_{a+b} w_{a+lam b}.  A local product pairs a row-0 triple t0
and a row-1 triple t1 sharing a variable u (the centre).  Its cross pairs are {a,b} x {c,d},
t0 = u a b, t1 = u c d.  Claim: for nonharmonic lam (lam not in {2, -1, 1/2}) every cross pair determines
(t0, group of u) and is not a pair inside a triple of row 0 or row 1.  For harmonic lam the claim must fail
(LB39 exists)."""
import itertools
def run(p, lam):
    row = lambda a: [(('y', b % p), ('z', (a + b) % p), ('w', (a + lam * b) % p)) for b in range(p)]
    R0, R1 = row(0), row(1)
    code = set()
    for t in R0 + R1:
        for q in itertools.combinations(t, 2): code.add(frozenset(q))
    owner = {}; clash = 0; incode = 0; nprod = 0
    for i0, t0 in enumerate(R0):
        for t1 in R1:
            sh = set(t0) & set(t1)
            assert len(sh) <= 1
            if not sh: continue
            nprod += 1
            u = next(iter(sh))
            ab = [v for v in t0 if v != u]; cd = [v for v in t1 if v != u]
            for a in ab:
                for c in cd:
                    q = frozenset((a, c))
                    if q in code: incode += 1
                    key = (i0, u[0])
                    if owner.setdefault(q, key) != key: clash += 1
    return nprod, clash, incode
for p in (5, 7, 11, 13, 17):
    harm = {2 % p, (p - 1) % p, pow(2, -1, p)}
    bad = []
    for lam in range(2, p):
        nprod, clash, incode = run(p, lam)
        assert nprod == 3 * p
        ok = (clash == 0 and incode == 0)
        if ok != (lam not in harm): bad.append(lam)
    print(f"p={p}: harmonic {sorted(harm)}; parameters where (claim holds) != (nonharmonic): {bad}")
