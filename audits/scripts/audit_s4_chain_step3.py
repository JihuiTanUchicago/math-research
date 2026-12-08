#!/usr/bin/env python3
"""Second AI audit, run 127: proofs/S4_CHAIN_CLAUDE.md, Step 3 (displayed inequality) and Step 4 (column formula).
C1: for random outer data (S, G_L, G_R, U on S_BC, V on S_AD), exact rationals:
      E_(U on S_AD, V on S_BC) 2^(-rank F)  <=  E_(x,y) P_Lambda(p_bc^T Lambda q_bc = 0 for all bc in S_BC).
C2: for fixed (Lambda, y, S, G_L, G_R): P_x(all conditions) = prod over c of 2^(-rank N_u[R, C1]) with
    N_u = G_L o (Lambda D_u K), u = {d : G_R[c,d] = 1}, R = {a : ac in S}, C1 = {b : bc in S}.
m = 2 (parts A, B, C, D of size 2), p = 0.3, q = 0.6."""
import itertools, random
from fractions import Fraction as F
rnd = random.Random(1272); m = 2; p, q = 0.3, 0.6
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v == 0: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r
I = list(itertools.product(range(m), repeat=2))
def sample():
    S = {k: {ij: rnd.random() < q for ij in I} for k in ("AC", "BD", "AD", "BC")}
    GL = {ij: rnd.random() < p for ij in I}; GR = {ij: rnd.random() < p for ij in I}
    return S, GL, GR
def C1(trials=150):
    worst = F(0); n = 0
    for _ in range(trials):
        S, GL, GR = sample()
        sad = [ij for ij in I if S["AD"][ij]]; sbc = [ij for ij in I if S["BC"][ij]]
        Ubc = {ij: S["BC"][ij] and rnd.random() < .5 for ij in I}; Vad = {ij: S["AD"][ij] and rnd.random() < .5 for ij in I}
        lhs = F(0)
        for ub in itertools.product((0, 1), repeat=len(sad)):
            Uad = {ij: 0 for ij in I}; Uad.update(zip(sad, ub))
            for vb in itertools.product((0, 1), repeat=len(sbc)):
                Vbc = {ij: 0 for ij in I}; Vbc.update(zip(sbc, vb))
                rows = []
                for (a, c) in I:
                    r = 0
                    for j, (b, d) in enumerate(I):
                        if S["AC"][a, c] and S["BD"][b, d] and GL[a, b] and GR[c, d] and ((Uad[a, d] & Vbc[b, c]) ^ (Vad[a, d] & Ubc[b, c])): r |= 1 << j
                    rows.append(r)
                lhs += F(1, 2**rank(rows))
        lhs /= 2**(len(sad) + len(sbc))
        rhs = F(0)
        for xb in itertools.product((0, 1), repeat=m*m):
            x = dict(zip(I, xb))
            for yb in itertools.product((0, 1), repeat=m*m):
                y = dict(zip(I, yb))
                forms = []
                for (b, c) in sbc:
                    f = 0
                    for j, (a, d) in enumerate(sad):
                        if GL[a, b] and x[a, c] and S["AC"][a, c] and y[b, d] and S["BD"][b, d] and GR[c, d]: f |= 1 << j
                    forms.append(f)
                rhs += F(1, 2**rank(forms))
        rhs /= 4**(m*m)
        assert lhs <= rhs, (lhs, rhs)
        n += 1; worst = max(worst, lhs/rhs)
    print("C1 Step 3 inequality: %d outer configurations, exact, no violation; max lhs/rhs = %.3f" % (n, worst))
def C2(trials=150):
    n = 0
    for _ in range(trials):
        S, GL, GR = sample()
        Lam = {ij: S["AD"][ij] and rnd.random() < .5 for ij in I}; y = {ij: rnd.random() < .5 for ij in I}
        cnt = 0
        for xb in itertools.product((0, 1), repeat=m*m):
            x = dict(zip(I, xb)); ok = True
            for (b, c) in I:
                if not S["BC"][b, c]: continue
                t = 0
                for (a, d) in I:
                    t ^= Lam[a, d] & GL[a, b] & x[a, c] & S["AC"][a, c] & y[b, d] & S["BD"][b, d] & GR[c, d]
                if t: ok = False; break
            cnt += ok
        lhs = F(cnt, 2**(m*m)); rhs = F(1)
        for c in range(m):
            rows = []
            for a in range(m):
                if not S["AC"][a, c]: continue
                r = 0
                for b in range(m):
                    if not S["BC"][b, c]: continue
                    Qab = 0
                    for d in range(m):
                        Qab ^= Lam[a, d] & GR[c, d] & y[b, d] & S["BD"][b, d]
                    if GL[a, b] and Qab: r |= 1 << b
                rows.append(r)
            rhs /= 2**rank(rows)
        assert lhs == rhs; n += 1
    print("C2 Step 4 column formula: %d configurations, exact equality in all" % n)
C1(); C2()
