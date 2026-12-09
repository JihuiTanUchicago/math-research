#!/usr/bin/env python3
"""Audit run 132: proofs/SPARSE_VDC_CLAUDE.md. Independent exact check of the Theorem, null and PLANTED
(the author's r1627 script checks only the null form), and of Step 5 (A = M[S', S']).
P = set of monomial bitmasks on N coordinates. Exhaustive over x, S, h_1..h_(D-2)."""
import random, itertools
random.seed(1320)
def ev(P, x): return sum(1 for mo in P if mo & x == mo) & 1
def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk
def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0: return
        s = (s - 1) & mask
def deriv(P, hs, y, E=0):
    t = 0
    for r in range(len(hs) + 1):
        for I in itertools.combinations(hs, r):
            z = y
            for h in I: z ^= h
            t ^= ev(P, z | E)
    return t
def altmatrix(P, hs, N, E=0):
    Q = lambda y: deriv(P, hs, y, E)
    q0 = Q(0); qi = [Q(1 << i) for i in range(N)]; rows = [0] * N
    for i in range(N):
        for j in range(i + 1, N):
            if Q((1 << i) | (1 << j)) ^ qi[i] ^ qi[j] ^ q0: rows[i] |= 1 << j; rows[j] |= 1 << i
    return rows
tot = viol = step5 = 0; worst = 0.0
for D, N, npoly in [(2, 5, 6), (3, 5, 8), (4, 5, 5)]:
    for _ in range(npoly):
        monos = [m for m in range(1 << N) if bin(m).count("1") <= D]
        P = set(m for m in monos if random.random() < 0.4)
        P.add(random.choice([m for m in monos if bin(m).count("1") == D]))
        for E in [0, 1, 0b10100]:
            for p in [0.5, 0.25, 0.1]:
                q = 2 * p; full = (1 << N) - 1
                lhs = 0.0
                for x in range(1 << N):
                    w = 1.0
                    for i in range(N): w *= p if x >> i & 1 else 1 - p
                    lhs += w * (-1) ** ev(P, x | E)
                lhs = abs(lhs) ** (2 ** (D - 2))
                rhs = 0.0
                for S in range(1 << N):
                    wS = 1.0
                    for i in range(N): wS *= q if S >> i & 1 else 1 - q
                    if wS == 0: continue
                    Sp = S & ~E & full; hl = list(subsets(Sp)); acc = 0.0
                    for hs in itertools.product(hl, repeat=D - 2):
                        M = altmatrix(P, hs, N)                      # matrix of the unplanted P, as in the Theorem
                        rk = rank([M[i] & Sp for i in range(N) if Sp >> i & 1])
                        acc += 2.0 ** (-rk / 2)
                        if E and random.random() < 0.02:             # Step 5, planted: A = M[S', S']
                            # planted restriction: coordinates of E set to 1, outside S u E set to 0
                            A = altmatrix(P, hs, N, E)
                            step5 += any((A[i] ^ M[i]) & Sp for i in range(N) if Sp >> i & 1)
                    rhs += wS * acc / len(hl) ** (D - 2)
                tot += 1; viol += lhs > rhs + 1e-12
                if rhs > 0: worst = max(worst, lhs / rhs)
print("Theorem (null E = 0 and planted E != 0): cases", tot, "violations", viol, "max lhs/rhs %.4f" % worst)
print("Step 5 planted, A != M[S',S'] on sampled (S, h):", step5)
