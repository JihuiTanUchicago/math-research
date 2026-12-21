#!/usr/bin/env python3
"""Audit run 351 (pass 2 of row 26c-5ze).  Exact checks on SPW rooted densities (Sections 47, 53 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md):
 (A) the family S_{q,t} refuting the auditor variant DC' of run 191:
     t_planted / t_host = q (eps/p)^q (1 + ((q-1)/(q-2))^t), with R - v q-colourable;
 (B) Auditor Lemma DOM+ (run 351): t_host >= (p/eps)^(d_u) t_planted E_mu[#dense parts unused on N(u)] / q,
     hence t_planted > t_host forces d_u >= q when eps <= p/2; random rooted patterns.
Standard library only.  Usage: python3 audit_routeB_r1194_dcprime_pass2.py"""
from fractions import Fraction as Fr
from itertools import product
import random

def dens(n_extra, edges, q, wa, eps, p, lu, stats=False):
    """v = 0 (label 0), u = 1 (label lu), extras 2..; labels 0 = sparse part, 1..q dense."""
    w = (1 - wa) / q
    tot = Fr(0); miss = Fr(0)
    nu = [b for (a, b) in edges if a == 1] + [a for (a, b) in edges if b == 1]
    for lab in product(range(q + 1), repeat=n_extra):
        L = (0, lu) + lab
        wt = Fr(1)
        for x in lab:
            wt *= wa if x == 0 else w
        for a, b in edges:
            la, lb = L[a], L[b]
            if la == lb: wt = 0; break
            wt *= eps if (la == 0 or lb == 0) else p
        if wt:
            tot += wt
            if stats: miss += wt * (q - len({L[x] for x in nu}))
    return (tot, miss) if stats else tot

def family(q, t):
    K = list(range(2, q)); x, y, z = q, q + 1, q + 2; S = list(range(q + 3, q + 3 + t))
    ex = K + [x, y, z] + S
    E = [(a, b) for i, a in enumerate(K) for b in K[i + 1:]]
    E += [(k, x) for k in K] + [(k, y) for k in K] + [(k, z) for k in K] + [(y, z)]
    E += [(z, s) for s in S] + [(x, s) for s in S]
    E += [(1, a) for a in K + [x, y]] + [(0, a) for a in ex]
    return len(ex), E

def colourable_minus_v(n_extra, edges, q):
    E = [(a, b) for a, b in edges if a != 0]
    for lab in product(range(1, q + 1), repeat=n_extra):
        L = (0, 1) + lab
        if all(L[a] != L[b] for a, b in E): return True
    return False

print("(A) family S_{q,t}")
ok = True
for q, t, wa, eps, p in [(3, 1, Fr(3, 10), Fr(3, 10), Fr(3, 5)), (3, 1, Fr(1, 5), Fr(1, 4), Fr(1, 2)),
                         (3, 2, Fr(3, 10), Fr(1, 4), Fr(3, 5)), (3, 3, Fr(3, 10), Fr(1, 5), Fr(3, 5)),
                         (3, 5, Fr(3, 10), Fr(3, 20), Fr(3, 5)), (4, 1, Fr(3, 10), Fr(3, 10), Fr(3, 5)),
                         (4, 3, Fr(1, 4), Fr(7, 20), Fr(7, 10)), (5, 1, Fr(3, 10), Fr(7, 20), Fr(7, 10))]:
    n, E = family(q, t)
    tp = dens(n, E, q, wa, eps, p, 0); th = dens(n, E, q, wa, eps, p, 1)
    pred = q * (eps / p) ** q * (1 + Fr(q - 1, q - 2) ** t)
    col = colourable_minus_v(n, E, q)
    good = th > 0 and tp / th == pred and col
    ok &= good
    print(f"  q={q} t={t} w_a={wa} eps/p={eps/p} extras={n} edges={len(E)} C(q+1,2)={q*(q+1)//2}: ratio {tp/th} = {float(tp/th):.4f}"
          f" formula {'OK' if tp/th == pred else 'MISMATCH'}; R-v q-colourable: {col}; violates domination: {tp > th}")
print("  all exact:", ok)

print("(B) Lemma DOM+ on random rooted patterns")
random.seed(351)
cnt = viol = bad = tight = 0
for trial in range(1500):
    q = random.choice([2, 3, 4]); r = random.randint(1, 5 if q < 4 else 4)
    pairs = [(a, b) for a in range(r + 2) for b in range(a + 1, r + 2) if (a, b) != (0, 1)]
    E = [e for e in pairs if random.random() < random.choice([0.3, 0.5, 0.7])]
    du = sum(1 for e in E if 1 in e)
    if du == 0: continue
    wa = Fr(random.randint(1, 5), 10); p = Fr(random.randint(4, 9), 10); eps = p / random.choice([2, 2, 3, Fr(5, 2)])
    tp, miss = dens(r, E, q, wa, eps, p, 0, True)
    if tp == 0: continue
    th = dens(r, E, q, wa, eps, p, 1)
    cnt += 1
    low = (p / eps) ** du * miss / q
    if th < low: bad += 1
    if th == low: tight += 1
    if tp > th:
        viol += 1
        if du < q: bad += 1
print(f"  {cnt} patterns with t_planted > 0: violations of DOM+ or of 'violator implies d_u >= q': {bad}; equality cases {tight}; domination violators {viol}")
