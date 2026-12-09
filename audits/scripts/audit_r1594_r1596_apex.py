#!/usr/bin/env python3
"""Audit run 129: Sections 459 to 461 of MILESTONE_B_FILTERS_CLAUDE.md (R636 to R639).
T1 APEX-FACTOR product formula with the TRUE cofactor K (author's exact check used a random K).
T2 zero-apex event: h(x0 c) = 0 for all c in C forces T^x0 = 0 (counterexample to the single-apex
   exp(-c m^2) tails of C1465 / C1466 / C1467 as literally stated).
T3 double linearization M_u[b,g] = <h(bg), (L_g H_g)_b> with S-masks (q < 1).
T4 S-masked H_g: P(L H_g = 0) can exceed 2^(-rank L) (461.3 (a) needs the column restriction).
Densities p = pxy = 0.9 so that the tests are not vacuous (the nonzero counts are printed).
Standard library only. Usage: python3 audit_r1594_r1596_apex.py"""
import random, itertools
def det(rows):                     # rows: list of 6-bit ints; determinant over F2
    rows = list(rows); n = len(rows)
    for col in range(n):
        p = next((i for i in range(col, n) if rows[i] >> col & 1), None)
        if p is None: return 0
        rows[col], rows[p] = rows[p], rows[col]
        for i in range(n):
            if i != col and rows[i] >> col & 1: rows[i] ^= rows[col]
    return 1
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v:
            r += 1; lb = v & -v
            rows = [w ^ v if w & lb else w for w in rows]
    return r
def inst(rng, nA1, nB, nC, nD, nA2, nE, p=0.9, q=1.0, zero_apex=None, pxy=0.9):
    I = dict(A1=range(nA1), B=range(nB), C=range(nC), D=range(nD), A2=range(nA2), E=range(nE))
    bit = lambda: int(rng.random() < p)
    def hv(): return rng.randrange(64) if rng.random() < q else 0   # h_2..h_7 on one cross edge, S-masked
    I['GAB'] = [[bit() for b in I['B']] for a in I['A1']]
    I['GCD'] = [[bit() for d in I['D']] for c in I['C']]
    I['GCE'] = [[bit() for g in I['E']] for c in I['C']]
    I['GDE'] = [[bit() for g in I['E']] for d in I['D']]
    I['x'] = [[int(rng.random() < pxy) for c in I['C']] for a in I['A1']]
    I['y'] = [[int(rng.random() < pxy) for d in I['D']] for b in I['B']]
    I['had'] = [[hv() for d in I['D']] for a in I['A1']]
    I['hag'] = [[hv() for g in I['E']] for a in I['A1']]
    I['hbc'] = [[hv() for c in I['C']] for b in I['B']]
    I['hbg'] = [[hv() for g in I['E']] for b in I['B']]
    I['hxc'] = [[0 if x0 == zero_apex else hv() for c in I['C']] for x0 in I['A2']]
    I['hxd'] = [[hv() for d in I['D']] for x0 in I['A2']]
    return I
def K(I, x0, g, a, b, c, d, rag=None, rbg=None):
    return det([I['had'][a][d], I['hag'][a][g] if rag is None else rag, I['hbc'][b][c],
                I['hbg'][b][g] if rbg is None else rbg, I['hxc'][x0][c], I['hxd'][x0][d]])
def T(I, x0):                      # T[a][b][g]
    return [[[I['GAB'][a][b] & (sum(I['x'][a][c] & I['y'][b][d] & I['GCE'][c][g] & I['GDE'][d][g] & I['GCD'][c][d]
              & K(I, x0, g, a, b, c, d) for c in I['C'] for d in I['D']) & 1)
              for g in I['E']] for b in I['B']] for a in I['A1']]
def zero_prob(Tx, nA1, nB, nE):    # P_(u,v)(T(u,v,.) = 0), exact
    cnt = 0
    for u in itertools.product((0, 1), repeat=nA1):
        for v in itertools.product((0, 1), repeat=nB):
            if all(sum(u[a] & v[b] & Tx[a][b][g] for a in range(nA1) for b in range(nB)) % 2 == 0 for g in range(nE)):
                cnt += 1
    return cnt / 2 ** (nA1 + nB)
def t1(rng):
    n = dict(nA1=2, nB=2, nC=2, nD=2, nA2=2, nE=2); nontriv = 0
    for _ in range(40):
        I = inst(rng, **n)
        rhs = 1.0
        for x0 in I['A2']: rhs *= zero_prob(T(I, x0), 2, 2, 2)
        # direct: W_(x0 g)[(a,c),(b,d)] with apex masks nA(x0)_a = G_L[a,x0], nB(x0)_b = G_L[b,x0]
        cnt = 0
        for bits in itertools.product((0, 1), repeat=8):
            nA = [bits[0:2], bits[2:4]]; nB = [bits[4:6], bits[6:8]]
            ok = True
            for x0 in I['A2']:
                for g in I['E']:
                    s = 0
                    for a in I['A1']:
                        for b in I['B']:
                            for c in I['C']:
                                for d in I['D']:
                                    s ^= (I['x'][a][c] & I['y'][b][d] & nA[x0][a] & I['GCE'][c][g] & nB[x0][b] & I['GDE'][d][g]
                                          & I['GAB'][a][b] & I['GCD'][c][d] & K(I, x0, g, a, b, c, d))
                    if s: ok = False
            cnt += ok
        assert abs(cnt / 256 - rhs) < 1e-12, (cnt / 256, rhs)
        nontriv += rhs < 1
    print('T1 APEX-FACTOR, true cofactor: 40 instances, 0 failures, nontrivial (product < 1):', nontriv)
def t2(rng):
    nz = 0
    for _ in range(20):
        I = inst(rng, 3, 3, 3, 3, 2, 3, zero_apex=0)
        T0, T1 = T(I, 0), T(I, 1)
        assert all(v == 0 for A in T0 for Bv in A for v in Bv)
        nz += any(v for A in T1 for Bv in A for v in Bv)
    print('T2 zero apex (h(x0 C) = 0): T^x0 = 0 in 20/20 instances; the other apex has T != 0 in', nz, 'of 20')
def t3(rng):
    m = 3; tot = nzero = 0
    for _ in range(30):
        I = inst(rng, m, m, m, m, 1, m, q=0.9)
        u = [rng.randrange(2) for _ in range(m)]
        Tx = T(I, 0)
        for b in range(m):
            for g in range(m):
                Mu = sum(u[a] & Tx[a][b][g] for a in range(m)) & 1
                val = 0
                for k in range(6):
                    if not I['hbg'][b][g] >> k & 1: continue
                    for a in range(m):
                        if not u[a] or not I['GAB'][a][b]: continue
                        for k1 in range(6):
                            if not I['hag'][a][g] >> k1 & 1: continue
                            for c in range(m):
                                for d in range(m):
                                    if I['x'][a][c] & I['y'][b][d] & I['GCE'][c][g] & I['GDE'][d][g] & I['GCD'][c][d]:
                                        val ^= K(I, 0, g, a, b, c, d, rag=1 << k1, rbg=1 << k)
                assert val == Mu
                tot += 1; nzero += Mu
    print('T3 double linearization: %d entries, 0 failures, nonzero entries: %d' % (tot, nzero))
def t4():
    # L = one row (1,0,0,0,0,0) on a single block a; H = h(ag) S-masked with q = 1/2:
    # P(L H = 0) = 1 - q/2 = 0.75 > 2^(-rank L) = 0.5.
    q = 0.5
    print('T4 S-mask: rank L = 1, P(L H_g = 0) = %.2f > 2^(-1) for q = %.1f' % (1 - q / 2, q))
if __name__ == '__main__':
    rng = random.Random(129)
    t1(rng); t2(rng); t3(rng); t4()
