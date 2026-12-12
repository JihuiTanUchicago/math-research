#!/usr/bin/env python3
"""Audit run 186: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 791 to 806 (R184 to R189; R190 to R192 are audited elsewhere).
Standard library only. Usage: python3 audits/scripts/audit_routeB_r791_806.py      (about one minute)

T1 R186, exhaustive over F_2 for d = 3 (all triples of 2 x 2 matrices) and sampled for d = 4 over F_2, F_3:
   (E_11, ..., E_{d-1,d-1} all in span(M_g))  <=>  (exists u, X: offdiag(M_g) = u_g X and det[diag(M_g); u] != 0).
T2 R184: change of anchor, D'_p = D_p - (v_p / v_q') D_q', D'_q = -(v_q / v_q') D_q' (random rational instances).
T3 R189: the seed-191 support is isomorphic to the support of the polarized Segre map (search over permutations of
   the legs and of the values); generic form of the R189 criterion decides Q >= 3 over F_2 for the seed-191 support
   (expected: no) and for the positive control of round 799 (expected: yes).
T4 round 800: order of the scaling group Lambda over F_5 for the seed-191 support (64) and the control (128).
"""
import itertools, random, time
from fractions import Fraction as Fr

def rank_mod(rows, p):
    rows = [list(r) for r in rows]; rk = 0
    n = len(rows[0]) if rows else 0
    for c in range(n):
        s = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if s is None: continue
        rows[rk], rows[s] = rows[s], rows[rk]; inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def lhs(Ms, r, p):
    """E_ii in span(M_g) for every i (then the coefficient rows form A)"""
    flat = [[M[i][j] for i in range(r) for j in range(r)] for M in Ms]; rk = rank_mod(flat, p)
    for i in range(r):
        e = [0] * (r * r); e[i * r + i] = 1
        if rank_mod(flat + [e], p) != rk: return False
    return True
def rhs(Ms, r, p):
    d = len(Ms); off = [(i, j) for i in range(r) for j in range(r) if i != j]
    O = [[M[i][j] for i, j in off] for M in Ms]
    for u in itertools.product(range(p), repeat=d):
        if not any(u): continue
        # X determined by a group with u_g != 0
        g0 = next(g for g in range(d) if u[g]); inv = pow(u[g0], p - 2, p); X = [x * inv % p for x in O[g0]]
        if any((O[g][t] - u[g] * X[t]) % p for g in range(d) for t in range(len(off))): continue
        mat = [[Ms[g][i][i] for g in range(d)] for i in range(r)] + [list(u)]
        if rank_mod(mat, p) == d: return True
    return False
def T1():
    cnt = [0, 0]
    for vals in itertools.product(range(2), repeat=12):
        Ms = [[[vals[4 * g + 2 * i + j] for j in range(2)] for i in range(2)] for g in range(3)]
        a, b = lhs(Ms, 2, 2), rhs(Ms, 2, 2); assert a == b; cnt[a] += 1
    print("T1 R186, d = 3 over F_2, all 4096 triples: equivalence holds; (no restriction, restriction) =", cnt)
    rnd = random.Random(1)
    for p in (2, 3):
        cnt = [0, 0]
        for _ in range(6000):
            # biased sample: half the instances are built to have proportional off-diagonal parts
            r, d = 3, 4
            if rnd.random() < 0.6:
                u = [rnd.randrange(p) for _ in range(d)]; X = [[rnd.randrange(p) if i != j else 0 for j in range(r)] for i in range(r)]
                Ms = [[[(u[g] * X[i][j]) % p if i != j else rnd.randrange(p) for j in range(r)] for i in range(r)] for g in range(d)]
            else:
                Ms = [[[rnd.randrange(p) if rnd.random() < 0.5 else 0 for j in range(r)] for i in range(r)] for g in range(d)]
            a, b = lhs(Ms, r, p), rhs(Ms, r, p); assert a == b; cnt[a] += 1
        print("T1 R186, d = 4 over F_%d, 6000 sampled 4-tuples of 3 x 3 matrices: equivalence holds; (no, yes) =" % p, cnt)

def T2():
    rnd = random.Random(2); rr = lambda: Fr(rnd.randint(-6, 6), rnd.randint(1, 4)); ok = True
    for _ in range(300):
        d = 4; v = [Fr(rnd.choice([-3, -2, -1, 1, 2, 5])) for _ in range(d)]
        M = [[[rr() for _ in range(3)] for _ in range(3)] for _ in range(d)]
        comb = lambda X, Y, s: [[X[i][j] + s * Y[i][j] for j in range(3)] for i in range(3)]
        q, q2 = 0, 2
        D = {p: comb(M[p], M[q], -v[p] / v[q]) for p in range(d) if p != q}
        D2 = {p: comb(M[p], M[q2], -v[p] / v[q2]) for p in range(d) if p != q2}
        for p in range(d):
            if p in (q, q2): continue
            ok = ok and D2[p] == comb(D[p], D[q2], -v[p] / v[q2])
        ok = ok and D2[q] == [[-(v[q] / v[q2]) * x for x in row] for row in D[q2]]
    print("T2 R184 change of anchor (300 random rational instances): identities hold:", ok); assert ok

SEED191 = [(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)]
CONTROL = [(0,0,0),(0,3,1),(1,1,1),(1,3,2),(2,2,2),(2,0,3),(3,1,3),(3,2,0)]
def segre():
    # x = (a_0, a_1, b_0, b_1) -> indices 0..3 ; z = (d_0, d_1, c_0, c_1) -> 0..3 ; output (i, j) -> 2 i + j
    cells = []
    for i in range(2):
        for j in range(2):
            cells.append((2 * i + j, i, 2 + j))        # a_i c_j
            cells.append((2 * i + j, 2 + j, i))        # d_i b_j
    return cells
def T3():
    S = set(segre()); found = None
    for legs in itertools.permutations(range(3)):
        Z = [tuple(x[l] for l in legs) for x in SEED191]
        for p0 in itertools.permutations(range(4)):
            Z0 = [(p0[x[0]], x[1], x[2]) for x in Z]
            if set(x[0] for x in Z0 if 0) : pass
            for p1 in itertools.permutations(range(4)):
                Z1 = [(x[0], p1[x[1]], x[2]) for x in Z0]
                # the third permutation is forced cell by cell if an isomorphism exists
                for p2 in itertools.permutations(range(4)):
                    if set((x[0], x[1], p2[x[2]]) for x in Z1) == S: found = (legs, p0, p1, p2); break
                if found: break
            if found: break
        if found: break
    print("T3 R189: seed-191 support isomorphic to the polarized Segre support:", found is not None, found)
    assert found
    def q3_f2(Z):
        """generic R189 criterion over F_2, output leg = first coordinate: x_1..3, z_1..3 in F_2^4, k != 0 with
        N_ij = T(x_i, z_j) in {0, k} for i != j and N_11, N_22, N_33, k independent"""
        tab = [[0] * 16 for _ in range(16)]
        for x in range(16):
            for z in range(16):
                n = 0
                for (g, v, w) in Z:
                    if (x >> v) & 1 and (z >> w) & 1: n ^= 1 << g
                tab[x][z] = n
        def indep(vs):
            span = {0}
            for v in vs:
                if v in span: return False
                span |= {s ^ v for s in span}
            return True
        for k in range(1, 16):
            ok0k = (0, k)
            for x1 in range(1, 16):
                for x2 in range(1, 16):
                    for x3 in range(1, 16):
                        xs = (x1, x2, x3); cand = []
                        for j in range(3):
                            cj = set(tab[xs[j]][z] for z in range(16)
                                     if all(tab[xs[i]][z] in ok0k for i in range(3) if i != j))
                            cj.discard(0); cj.discard(k)
                            if not cj: break
                            cand.append(cj)
                        else:
                            for n1 in cand[0]:
                                for n2 in cand[1]:
                                    for n3 in cand[2]:
                                        if indep([k, n1, n2, n3]): return True
        return False
    t = time.time(); a = q3_f2(SEED191); b = q3_f2(CONTROL)
    print("T3 generic criterion over F_2: Q >= 3 for the seed-191 support:", a, "; for the control:", b, "(%.0f s)" % (time.time() - t))
    assert (a, b) == (False, True)

def T4(p=5):
    out = []
    for Z in (SEED191, CONTROL):
        n = 0
        for lam in itertools.product(range(1, p), repeat=4):
            hit = False
            for mu in itertools.product(range(1, p), repeat=4):
                kap = {}
                if all(kap.setdefault(g, lam[v] * mu[w] % p) == lam[v] * mu[w] % p for (g, v, w) in Z): hit = True; break
            n += hit
        out.append(n)
    print("T4 round 800, |Lambda| over F_5 (seed-191 support, control):", out); assert out == [64, 128]

if __name__ == '__main__':
    t0 = time.time(); T1(); T2(); T4(); T3(); print('total %.0f s' % (time.time() - t0))
