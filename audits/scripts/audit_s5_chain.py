#!/usr/bin/env python3
"""Second AI audit, run 128: independent checks for proofs/S5_CHAIN_CLAUDE.md (R632) and
Sections 452 to 454 of MILESTONE_B_FILTERS_CLAUDE.md (R629, R630, R631).
Written from the statements only (formula of R621 with S-masks); does not import the author's scripts.
E1 Section 3 (APEX-ROW): F is affine in the bits u_ad; W_ad = displayed formula; support in row block a.
E2 Section 4: exact inequality E_u 2^(-rank F) <= E_y prod_a 2^(-r_a), all u and y enumerated.
E3 Section 6 (row-span identity with S-masks): V_a = G_R o Q, rows of Q from eta, nu.
E4 453.1 (ROW-LINEAR): coefficient of w_d2 = h2(a d2) in V_a.
E5 pivot bound of 7 (2): P(sum y_i delta_i = v) <= (1 - q/2)^rank, exhaustive small cases.
E6 Monte Carlo of r_a = rank V_a (masked), growth with m.
"""
import random, itertools, sys
from fractions import Fraction
rnd = random.Random(20261209)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; hb = p.bit_length() - 1
        rows = [r ^ p if (r >> hb) & 1 else r for r in rows]
        rows = [r for r in rows if r]
    return rk

PERMS3 = list(itertools.permutations(range(3))); PERMS4 = list(itertools.permutations(range(4)))

class Inst:
    def __init__(s, m, p, q, extraL=0, extraR=0):
        s.m = m
        s.A = list(range(m)); s.B = list(range(m, 2*m)); s.XL = list(range(2*m, 2*m+extraL))
        s.L = s.A + s.B + s.XL; o = len(s.L)
        s.C = list(range(o, o+m)); s.D1 = list(range(o+m, o+2*m)); s.D2 = list(range(o+2*m, o+3*m))
        s.XR = list(range(o+3*m, o+3*m+extraR)); s.R = s.C + s.D1 + s.D2 + s.XR
        s.G = {}
        for P in (s.L, s.R):
            for i in P:
                for j in P:
                    if i < j:
                        v = int(rnd.random() < p); s.G[(i, j)] = v; s.G[(j, i)] = v
        s.S = {(l, r): int(rnd.random() < q) for l in s.L for r in s.R}
        s.h = [{e: (rnd.getrandbits(1) if s.S[e] else 0) for e in s.S} for _ in range(4)]
        s.rows = [(a, c) for a in s.A for c in s.C if s.S[(a, c)]]
        s.cols = [(b, d) for b in s.B for d in s.D1 if s.S[(b, d)]]
    def perm4(s, es, h=None):
        h = h or s.h; t = 0
        for sg in PERMS4:
            t ^= h[sg[0]][es[0]] & h[sg[1]][es[1]] & h[sg[2]][es[2]] & h[sg[3]][es[3]]
        return t
    def pi3(s, es):
        t = 0
        for sg in PERMS3:
            t ^= s.h[1+sg[0]][es[0]] & s.h[1+sg[1]][es[1]] & s.h[1+sg[2]][es[2]]
        return t
    def entry(s, a, c, b, d2, h=None):
        G = s.G
        if not (G[(a, b)] and G[(c, d2)]): return 0
        t = 0
        for g in s.R:
            if g != c and g != d2 and G[(c, g)] and G[(d2, g)]:
                t ^= s.perm4(((a, d2), (a, g), (b, c), (b, g)), h)
        for x in s.L:
            if x != a and x != b and G[(a, x)] and G[(b, x)]:
                t ^= s.perm4(((a, d2), (b, c), (x, c), (x, d2)), h)
        return t
    def F(s, h=None):
        return [[s.entry(a, c, b, d2, h) for (b, d2) in s.cols] for (a, c) in s.rows]
    def W(s, a, d):
        G = s.G
        return [[(G[(a, b)] & G[(c, d2)] & G[(c, d)] & G[(d2, d)] & s.pi3(((a, d2), (b, c), (b, d)))) if a2 == a else 0
                 for (b, d2) in s.cols] for (a2, c) in s.rows]
    def ubits(s): return [(a, d) for a in s.A for d in s.D2 if s.S[(a, d)]]

def mrank(M): return rank([int(''.join(map(str, r)), 2) if r else 0 for r in M])
def xor(M, N): return [[x ^ y for x, y in zip(r, t)] for r, t in zip(M, N)]

def E1():
    nb = ne = nz = 0
    for trial in range(40):
        I = Inst(2, (0.6, 0.9, 1.0)[trial % 3], (0.8, 0.95)[trial % 2], extraL=trial % 2, extraR=(trial // 2) % 2)
        if not I.rows or not I.cols: continue
        ub = I.ubits(); base = [dict(x) for x in I.h]
        h0 = [dict(x) for x in base]
        for e in ub: h0[0][e] = 0
        F0 = I.F(h0)
        for e in ub:
            h1 = [dict(x) for x in h0]; h1[0][e] = 1
            D = xor(I.F(h1), F0); Wf = I.W(*e)
            assert D == Wf, ('W mismatch', trial, e)
            nb += 1; ne += len(I.rows) * len(I.cols); nz += sum(map(sum, Wf))
        acc = F0
        for e in ub:
            if base[0][e]: acc = xor(acc, I.W(*e))
        assert acc == I.F(base), 'affine decomposition'
    print('E1 APEX-ROW: %d bits u_ad, %d entries, coefficient = displayed W_ad (zero outside row block a), F = F0 + sum u W: no mismatch; %d nonzero coefficients' % (nb, ne, nz))

def E2():
    n = 0; mx = Fraction(0); nt = 0
    while n < 60:
        I = Inst(2, (0.7, 0.9, 1.0)[n % 3], (0.85, 1.0)[n % 2])
        ub = I.ubits()
        if len(I.rows) < 2 or len(I.cols) < 2 or not ub: continue
        h0 = [dict(x) for x in I.h]
        for e in ub: h0[0][e] = 0
        F0 = I.F(h0); Ws = [I.W(*e) for e in ub]
        lhs = Fraction(0)
        for bits in itertools.product((0, 1), repeat=len(ub)):
            M = F0
            for bt, Wm in zip(bits, Ws):
                if bt: M = xor(M, Wm)
            lhs += Fraction(1, 2 ** mrank(M))
        lhs /= 2 ** len(ub)
        rhs = Fraction(0); nc = len(I.cols)
        for y in itertools.product((0, 1), repeat=nc):
            pr = Fraction(1)
            for a in I.A:
                ridx = [i for i, (a2, c) in enumerate(I.rows) if a2 == a]
                vecs = []
                for (e, Wm) in zip(ub, Ws):
                    if e[0] != a: continue
                    v = 0
                    for i in ridx:
                        v = (v << 1) | (sum(Wm[i][j] & y[j] for j in range(nc)) & 1)
                    vecs.append(v)
                pr *= Fraction(1, 2 ** rank(vecs))
            rhs += pr
        rhs /= 2 ** nc
        assert lhs <= rhs, (lhs, rhs)
        if rhs < 1: nt += 1; mx = max(mx, lhs / rhs)
        n += 1
    print('E2 Section 4: %d instances, E_u 2^(-rank F) <= E_y prod_a 2^(-r_a) exactly, no violation; %d instances with rhs < 1, max lhs/rhs among them = %.3f' % (n, nt, float(mx)))

def Va_direct(I, a, y1):
    G = I.G; Ca = [c for c in I.C if I.S[(a, c)]]; Da = [d for d in I.D2 if I.S[(a, d)]]
    V = [[0] * len(Da) for _ in Ca]
    for i, c in enumerate(Ca):
        for j, d in enumerate(Da):
            if not G[(c, d)]: continue
            t = 0
            for b in I.B:
                if not G[(a, b)]: continue
                for d2 in I.D1:
                    if y1[(b, d2)] and G[(c, d2)] and G[(d2, d)]:
                        t ^= I.pi3(((a, d2), (b, c), (b, d)))
            V[i][j] = t
    return V, Ca, Da

def E3():
    ne = 0; nz = 0
    for trial in range(30):
        I = Inst(3 if trial % 2 else 2, (0.6, 0.9, 1.0)[trial % 3], (0.8, 0.95)[trial % 2]); G = I.G
        y1 = {(b, d2): (rnd.getrandbits(1) if I.S[(b, d2)] else 0) for b in I.B for d2 in I.D1}
        for a in I.A:
            # V_a from W_ad y (Section 4) and from the direct sum
            V, Ca, Da = Va_direct(I, a, y1)
            for j, d in enumerate(Da):
                Wm = I.W(a, d)
                for i, c in enumerate(Ca):
                    ri = I.rows.index((a, c))
                    val = sum(Wm[ri][k] & y1[I.cols[k]] for k in range(len(I.cols))) & 1
                    assert val == V[i][j]
            # Section 6: eta, nu
            for i, c in enumerate(Ca):
                for j, d in enumerate(Da):
                    qv = 0
                    for b in I.B:
                        if not I.S[(b, c)]: continue
                        for jj in (1, 2, 3):
                            if not I.h[jj][(b, c)]: continue
                            eta = 0
                            for k in (1, 2, 3):
                                if k == jj: continue
                                l = 6 - jj - k
                                nu = 0
                                if G[(a, b)]:
                                    for d2 in I.D1:
                                        nu ^= G[(c, d2)] & G[(d2, d)] & y1[(b, d2)] & I.h[l][(a, d2)]
                                eta ^= I.h[k][(b, d)] & nu
                            qv ^= eta
                    assert V[i][j] == (G[(c, d)] & qv), 'row-span identity'
                    ne += 1; nz += V[i][j]
    print('E3 row-span identity with S-masks (Section 6) and V_a = (W_ad y) (Section 4): %d entries, no mismatch; %d nonzero' % (ne, nz))

def E4():
    ne = 0; nz = 0
    for trial in range(20):
        I = Inst(3, (0.6, 0.9, 1.0)[trial % 3], (0.8, 0.95)[trial % 2]); G = I.G
        y1 = {(b, d2): (rnd.getrandbits(1) if I.S[(b, d2)] else 0) for b in I.B for d2 in I.D1}
        a = I.A[0]
        for d2 in I.D1:
            if not I.S[(a, d2)]: continue
            old = I.h[1][(a, d2)]
            I.h[1][(a, d2)] = 0; V0, Ca, Da = Va_direct(I, a, y1)
            I.h[1][(a, d2)] = 1; V1, _, _ = Va_direct(I, a, y1)
            I.h[1][(a, d2)] = old
            for i, c in enumerate(Ca):
                for j, d in enumerate(Da):
                    sv = 0
                    for b in I.B:
                        sv ^= G[(a, b)] & y1[(b, d2)] & ((I.h[2][(b, c)] & I.h[3][(b, d)]) ^ (I.h[3][(b, c)] & I.h[2][(b, d)]))
                    assert V0[i][j] ^ V1[i][j] == (G[(c, d)] & G[(c, d2)] & G[(d2, d)] & sv)
                    ne += 1; nz += V0[i][j] ^ V1[i][j]
    print('E4 ROW-LINEAR (453.1): coefficient of w_d2 = E_d2, %d entries, no mismatch; %d nonzero' % (ne, nz))

def E5():
    n = 0; worst = 0.0
    for trial in range(300):
        k = rnd.randint(1, 6); N = rnd.randint(1, 5)
        rows = [rnd.getrandbits(N) for _ in range(k)]; rk = rank(rows)
        for beta in (Fraction(1, 10), Fraction(3, 10), Fraction(1, 2)):
            dist = {}
            for ys in itertools.product((0, 1), repeat=k):
                v = 0; pr = Fraction(1)
                for yi, r in zip(ys, rows):
                    if yi: v ^= r; pr *= beta
                    else: pr *= 1 - beta
                dist[v] = dist.get(v, 0) + pr
            mxp = max(dist.values()); assert mxp <= (1 - beta) ** rk
            n += 1; worst = max(worst, float(mxp / (1 - beta) ** rk))
    print('E5 pivot bound: %d cases, max_v P(z = v) <= (1 - beta)^rank for beta <= 1/2, no violation; max ratio %.3f' % (n, worst))

def E6():
    print('E6 Monte Carlo of r_a = rank V_a with S-masks (row a = first row of A1; y1, masks, h random):')
    print('   p    q    m  samples  mean r_a  min  max  mean |C_a|')
    for (p, q) in ((0.5, 1.0), (0.3, 0.6)):
        for m in ((6, 10, 14, 18) if p == 0.5 else (6, 10, 14, 18, 26, 34)):
            rs = []; ca = 0; ns = 24 if m <= 14 else (12 if m <= 18 else 6)
            for _ in range(ns):
                I = Inst(m, p, q)
                y1 = {(b, d2): (rnd.getrandbits(1) if I.S[(b, d2)] else 0) for b in I.B for d2 in I.D1}
                V, Ca, Da = Va_direct(I, I.A[0], y1); ca += len(Ca)
                rs.append(mrank(V) if V and V[0] else 0)
            print('  %.1f  %.1f  %2d  %3d      %5.2f   %3d  %3d   %5.1f' % (p, q, m, ns, sum(rs) / len(rs), min(rs), max(rs), ca / ns))
            sys.stdout.flush()

if __name__ == '__main__':
    E1(); E2(); E3(); E4(); E5(); E6()
