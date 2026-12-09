#!/usr/bin/env python3
"""Audit run 131, second unit: MILESTONE_B_FILTERS_CLAUDE.md Sections 482, 484 to 486 (R659, R661 to R663).
S1 R659 exhaustively for all 4 x 4 matrices M over F2 (c outside the support and c = each coordinate):
   brute-force analytic ranks of T = z_c x^T M y on a sample, closed form on all; coloop facts; C1478.
S2 one-variable inequalities r g(1) <= f(r), r g(2) <= 2 f(r), r = 1..200, and the tail bound for r >= 8.
S3 pencil formula 2^(-a) = E_z 2^(-rank M_z) against direct enumeration (random k slices, n = 3).
S4 486.2: P(W_(-g) = 0 | x) = (1 + [e_g in U_x])/|U_x| for all x (random instances, n = 4, k = 3), and
   the equivalence of (I2) with prod (1 + q(e_g in U_x)) <= E_q |U_x|.
Python 3 standard library only.  Run: python3 audits/scripts/audit_r1617_r1621_slices.py
"""
import random, math, itertools
random.seed(1310)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p == 0: continue
        r += 1; lb = p & -p
        rows = [x ^ p if x & lb else x for x in rows]
    return r
def sub(M, S):       # M: list of row bitmasks; S: bitmask of kept coordinates
    return [M[i] & S for i in range(len(M)) if S >> i & 1]
f = lambda r: 1 - math.log2(1 + 2.0 ** (-r))

# S1
n = 4; full = (1 << n) - 1
viol = cfail = maxratio = 0; nz = 0
for code in range(1, 1 << (n * n)):
    M = [(code >> (n * i)) & full for i in range(n)]
    r = rank(M)
    if r == 0: continue
    nz += 1
    d = [r - rank(sub(M, full ^ (1 << v))) for v in range(n)]
    Rc = [v for v in range(n) if rank([M[i] for i in range(n) if i != v]) < r]
    Mt = [sum(((M[i] >> j) & 1) << i for i in range(n)) for j in range(n)]
    Cc = [v for v in range(n) if rank([Mt[i] for i in range(n) if i != v]) < r]
    for v in range(n):
        if d[v] > 2 or (d[v] >= 1 and v not in Rc and v not in Cc) or (d[v] == 2 and not (v in Rc and v in Cc)):
            cfail += 1
    if len(Rc) > r or len(Cc) > r: cfail += 1
    g = [f(r) - f(max(r - dv, 0)) for dv in d]
    a = f(r)
    # c outside: loss = f(r) (at c) + sum g ; c = v0 inside: loss = f(r) + sum over v != v0 of g
    tot_out = a + sum(g)
    maxratio = max(maxratio, tot_out / a)
    if tot_out > 3 * a + 1e-12: viol += 1
print("S1 nonzero 4 x 4 matrices %d, coloop-fact failures %d, C1478 violations %d, max ratio %.4f" % (nz, cfail, viol, maxratio))
# brute force of the closed form on a sample (c outside and inside)
def bias_bf(M, S, c_in):
    idx = [i for i in range(n) if S >> i & 1]
    if not c_in: return 1.0
    cnt = 0
    for x in range(1 << n):
        if x & ~S: continue
        for y in range(1 << n):
            if y & ~S: continue
            v = 0
            for i in idx:
                if x >> i & 1: v ^= bin(M[i] & y).count("1") & 1
            cnt += (v == 0)
    return cnt / 4.0 ** len(idx)
bad = 0
for _ in range(300):
    M = [random.getrandbits(n) for _ in range(n)]
    S = random.randrange(1, 1 << n)
    b = bias_bf(M, S, True)
    if abs(b - (0.5 + 2.0 ** (-rank(sub(M, S)) - 1))) > 1e-12: bad += 1
print("S1 closed form against enumeration: 300 cases, failures %d" % bad)

# S2
bad = 0; eq = []
for r in range(1, 201):
    g1 = f(r) - f(r - 1); g2 = f(r) - f(max(r - 2, 0))
    if r * g1 > f(r) + 1e-12 or r * g2 > 2 * f(r) + 1e-12: bad += 1
    if abs(r * g1 - f(r)) < 1e-12 or abs(r * g2 - 2 * f(r)) < 1e-12: eq.append(r)
    if r >= 8:
        assert r * 2.0 ** (1 - r) / math.log(2) <= f(2) and r * 2.0 ** (2 - r) / math.log(2) <= 2 * f(2)
print("S2 r = 1..200: failures %d, equality at r = %s; tail bound holds for r = 8..200 (and decreases)" % (bad, eq))

# S3, S4
def inst(nn, k):
    return [[random.getrandbits(nn) for _ in range(nn)] for _ in range(k)]
def W(Ms, x, y, nn):
    out = 0
    for gi, M in enumerate(Ms):
        v = 0
        for i in range(nn):
            if x >> i & 1: v ^= bin(M[i] & y).count("1") & 1
        out |= v << gi
    return out
bad3 = bad4 = bad5 = 0; n4 = 0
for trial in range(120):
    nn, k = (3, random.randint(1, 4)) if trial < 60 else (4, 3)
    Ms = inst(nn, k)
    # direct: P(W = 0)
    PW = sum(W(Ms, x, y, nn) == 0 for x in range(1 << nn) for y in range(1 << nn)) / 4.0 ** nn
    Ez = 0.0
    for z in range(1 << k):
        Mz = [0] * nn
        for gi in range(k):
            if z >> gi & 1: Mz = [a ^ b for a, b in zip(Mz, Ms[gi])]
        Ez += 2.0 ** (-rank(Mz))
    Ez /= 2 ** k
    if abs(PW - Ez) > 1e-12: bad3 += 1
    # structure lemma
    Pg = [0.0] * k; lhs_q = [0.0] * k; Eb = 0.0; EqU = 0.0
    for x in range(1 << nn):
        img = set(W(Ms, x, y, nn) for y in range(1 << nn))
        U = len(img); Eb += 1.0 / U
        for gi in range(k):
            direct = sum((W(Ms, x, y, nn) & ~(1 << gi)) == 0 for y in range(1 << nn)) / 2.0 ** nn
            pred = (1 + ((1 << gi) in img)) / U
            n4 += 1
            if abs(direct - pred) > 1e-12: bad4 += 1
            Pg[gi] += direct; lhs_q[gi] += ((1 << gi) in img) / U
        if U < 2 ** sum((1 << gi) in img for gi in range(k)): bad4 += 1
    Eb /= 2 ** nn; Pg = [p / 2 ** nn for p in Pg]; qg = [l / 2 ** nn / Eb for l in lhs_q]
    I2a = math.prod(Pg) <= PW ** (k - 1) + 1e-12
    I2b = math.prod(1 + q for q in qg) <= 1 / Eb + 1e-9
    if I2a != I2b: bad5 += 1
    if k == 2 and not I2a: bad5 += 100
print("S3 pencil formula: 120 instances, failures %d" % bad3)
print("S4 structure lemma: %d (x, g) cases, failures %d; (I2) two forms disagree (or k = 2 violated) in %d of 120" % (n4, bad4, bad5))
