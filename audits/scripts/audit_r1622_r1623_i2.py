#!/usr/bin/env python3
"""Second AI audit, run 133: independent check of MILESTONE_B Sections 487, 488 (R664, R665, F343, F344).
pi(A) = E_z 2^(-rank(sum over g in A of z_g M_g)), z uniform on F2^A, M_g random n x n matrices over F2.
U1 (I2): prod over g of pi([k] - g) <= pi([k])^(k-1)            (R664: observed, not proved)
U2 disjoint supermultiplicativity pi(A u B) >= pi(A) pi(B)       (R665: proved by rank subadditivity)
U3 log-supermodularity pi(A u B) pi(A n B) >= pi(A) pi(B) for overlapping A, B   (F344: fails)
Exact rational arithmetic.  Usage: python3 audit_r1622_r1623_i2.py
"""
import random
from fractions import Fraction as Fr
rnd = random.Random(1622)
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def pis(Ms, n):
    k = len(Ms); rk = [0] * (1 << k)
    for z in range(1 << k):
        rows = [0] * n
        for g in range(k):
            if z >> g & 1: rows = [a ^ b for a, b in zip(rows, Ms[g])]
        rk[z] = rank(rows)
    pi = {}
    for A in range(1 << k):
        zs = [z for z in range(1 << k) if z & ~A == 0]
        pi[A] = sum(Fr(1, 2 ** rk[z]) for z in zs) / len(zs)
    return pi
for (k, n, trials) in [(3, 3, 1500), (3, 4, 800), (4, 3, 600), (4, 4, 300), (5, 3, 150)]:
    v1 = v2 = v3 = 0; mx = Fr(0); full = (1 << k) - 1
    for _ in range(trials):
        dens = rnd.choice([0.2, 0.35, 0.5])
        Ms = [[sum((rnd.random() < dens) << j for j in range(n)) for _ in range(n)] for _ in range(k)]
        pi = pis(Ms, n)
        lhs = Fr(1)
        for g in range(k): lhs *= pi[full ^ (1 << g)]
        rhs = pi[full] ** (k - 1)
        if lhs > rhs: v1 += 1
        mx = max(mx, lhs / rhs)
        for A in range(1, 1 << k):
            for B in range(A + 1, 1 << k):
                if A & B == 0:
                    if pi[A | B] < pi[A] * pi[B]: v2 += 1
                elif A & B not in (A, B):
                    if pi[A | B] * pi[A & B] < pi[A] * pi[B]: v3 += 1
    print("k", k, "n", n, "families", trials, ": U1 violations", v1, "max ratio %.4f" % float(mx),
          "; U2 violations", v2, "; U3 (overlapping) violations", v3)
