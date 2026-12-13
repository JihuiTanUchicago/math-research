#!/usr/bin/env python3
"""Second AI audit, run 203 (audit pass 40 of proofs/STATUS_ROUTE_B_CLAUDE.md, rounds 1565 to 1584).
Standard library only.  Usage: python3 audits/scripts/audit_r1565_r1584_pass40_endtoend.py

E1  End-to-end exact check of the first two links of the s = 4 chain taken together
    (EXP-MOMENT 434.2 + dual count 434.3; requested in the last column of checklist row 26c-42-r126):
        E_(U_AD, V_BC) 2^(-rank F)  <=  E_(x,y) 2^(-dim span{l_ad : ad in S_AD})
                                     =  E_(x,y) E_Lambda 1[p_bc^T Lambda q_bc = 0 for all bc in S_BC]
    for fixed (G_L, G_R, S, V_AD, U_BC), with U_AD, V_BC uniform on the S-bits.  Both sides by full
    enumeration in exact rationals.  The right side is computed in the two forms (rank of the linear
    forms in V, and the count of Lambda), which must agree exactly.  Written from the formulas of
    Sections 427, 430.1, 434 without importing the scripts of runs 124 to 126.
E2  449.2, the one-variable inequality g(rho) >= kappa(q) A(rho) (repair of run 127), rechecked with
    other cells and the thresholds of part (a) recomputed.
"""
import random, math
from fractions import Fraction
rnd = random.Random(2026121303)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows if (r ^ p if r & lb else r)]
    return rk

def bern(p): return 1 if rnd.random() < p else 0

def E1_instance(m, p, q):
    R = range(m)
    GL = [[bern(p) for b in R] for a in R]            # GL[a][b]
    GR = [[bern(p) for d in R] for c in R]            # GR[c][d]
    S = {nm: [[bern(q) for j in R] for i in R] for nm in ('AC', 'BD', 'AD', 'BC')}   # S['BC'][b][c] etc.
    VAD = [[S['AD'][a][d] & bern(.5) for d in R] for a in R]
    UBC = [[S['BC'][b][c] & bern(.5) for c in R] for b in R]
    sad = [(a, d) for a in R for d in R if S['AD'][a][d]]
    sbc = [(b, c) for b in R for c in R if S['BC'][b][c]]
    sac = [(a, c) for a in R for c in R if S['AC'][a][c]]
    sbd = [(b, d) for b in R for d in R if S['BD'][b][d]]
    # ---- left side: all U_AD on sad, all V_BC on sbc
    lhs = Fraction(0)
    for ub in range(1 << len(sad)):
        U = [[0] * m for _ in R]
        for i, (a, d) in enumerate(sad): U[a][d] = (ub >> i) & 1
        for vb in range(1 << len(sbc)):
            V = [[0] * m for _ in R]
            for i, (b, c) in enumerate(sbc): V[b][c] = (vb >> i) & 1
            rows = []
            for (a, c) in sac:
                r = 0
                for (b, d) in sbd:
                    if GL[a][b] and GR[c][d] and ((U[a][d] & V[b][c]) ^ (VAD[a][d] & UBC[b][c])):
                        r |= 1 << (d * m + b)
                rows.append(r)
            lhs += Fraction(1, 1 << rank(rows))
    lhs /= (1 << len(sad)) * (1 << len(sbc))
    # ---- right side: x on sac, y on sbd
    rhs = Fraction(0); rhs2 = Fraction(0); do_count = len(sad) <= 6
    for xb in range(1 << len(sac)):
        x = {ac: (xb >> i) & 1 for i, ac in enumerate(sac)}
        for yb in range(1 << len(sbd)):
            y = {bd: (yb >> i) & 1 for i, bd in enumerate(sbd)}
            forms = []
            for (a, d) in sad:
                f = 0
                for i, (b, c) in enumerate(sbc):
                    if x.get((a, c), 0) and GR[c][d] and GL[a][b] and y.get((b, d), 0):
                        f |= 1 << i
                forms.append(f)
            rhs += Fraction(1, 1 << rank(forms))
            if do_count:
                # count Lambda on sad with sum_ad Lambda_ad * forms[ad] = 0 (entry bc of p^T Lambda q)
                cnt = 0
                for lb in range(1 << len(sad)):
                    acc = 0
                    for i in range(len(sad)):
                        if (lb >> i) & 1: acc ^= forms[i]
                    cnt += (acc == 0)
                rhs2 += Fraction(cnt, 1 << len(sad))
    n = (1 << len(sac)) * (1 << len(sbd))
    return lhs, rhs / n, (rhs2 / n if do_count else None), len(sad)

def E1():
    print('E1 end-to-end: E_(U_AD,V_BC) 2^(-rank F) <= E_(x,y) 2^(-rank forms) = E_(x,y) E_Lambda 1[dual conditions]')
    for (m, p, q, cnt) in ((2, .5, 1.0, 60), (2, .3, .6, 60), (2, math.exp(-2), 2 * math.exp(-2), 60),
                           (2, .7, .8, 60), (3, .5, 1.0, 3), (3, .3, .6, 25), (3, .7, .8, 6)):
        viol = mism = eq = nontriv = 0; worst = Fraction(0); mx = 0
        for _ in range(cnt):
            lhs, rhs, rhs2, nsad = E1_instance(m, p, q)
            if lhs > rhs: viol += 1
            if rhs2 is not None and rhs2 != rhs: mism += 1
            if lhs == rhs: eq += 1
            if rhs < 1: nontriv += 1
            worst = max(worst, lhs / rhs); mx = max(mx, nsad)
        print('  m=%d p=%.3f q=%.3f: %3d instances, violations %d, mismatches of the two right sides %d, '
              'equality %d, right side < 1 in %d, max lhs/rhs %.4f, max |S_AD| %d'
              % (m, p, q, cnt, viol, mism, eq, nontriv, float(worst), mx))

def E2():
    c = 21 / 32; a1 = math.log2(32 / 11)
    A = lambda rho: -math.log2(1 / 8 + (7 / 8) * 4.0 ** (-rho))
    kap = lambda q: -math.log2(1 - c * q ** 3) / a1
    g = lambda rho, q: -math.log2(1 - c * q * (1 - (1 - q * q) ** rho))
    print('E2 449.2: a1 = %.6f, A(2)/a1 = %.6f, 3/a1 = %.6f' % (a1, A(2) / a1, 3 / a1))
    print('  part (a): rho = 2 needs u <= 2 - A(2)/a1 = %.4f; rho >= 3 needs u <= %.4f; 0.62^2 = %.4f'
          % (2 - A(2) / a1, (3 - math.sqrt(9 - 4 * (3 - 3 / a1))) / 2, .62 ** 2))
    # part (b) with other cells: 12500 cells of [0.62, 0.70], rho = 2..13 and the tail rho >= 14 through A <= 3
    n = 12500; mn = 1e9
    for i in range(n):
        q1 = .62 + .08 * i / n; q2 = .62 + .08 * (i + 1) / n
        for rho in range(2, 14): mn = min(mn, g(rho, q1) - kap(q2) * A(rho))
        mn = min(mn, g(14, q1) - 3 * kap(q2))
    print('  part (b): min over %d cells of g(rho, q1) - kappa(q2) A(rho), rho = 2..13, and g(14, q1) - 3 kappa(q2): %.5f' % (n, mn))
    # direct fine grid on (0, 0.70], rho = 2..60
    mr = 1e9; arg = None
    for i in range(1, 7001):
        q = i / 10000
        for rho in range(2, 61):
            r = g(rho, q) / (kap(q) * A(rho))
            if r < mr: mr, arg = r, (q, rho)
    print('  grid q = 0.0001..0.7000, rho = 2..60: min ratio g/(kappa A) = %.5f at q = %.4f, rho = %d' % (mr, arg[0], arg[1]))
    lo, hi = .7, .75
    for _ in range(60):
        mid = (lo + hi) / 2
        if g(2, mid) >= kap(mid) * A(2): lo = mid
        else: hi = mid
    print('  first failure of the matching bound at rho = 2: q = %.4f' % lo)

if __name__ == '__main__':
    E1(); E2()
