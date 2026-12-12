#!/usr/bin/env python3
"""Audit run 186 (third item): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 807 to 815 (R193, R194, R195, F100, the
weight-<=r evaluation of round 811, the deletion inequality of round 808 / F102). Standard library only.
Usage: python3 audits/scripts/audit_routeB_r807_815.py      (about 20 s)"""
import itertools, random, time
from fractions import Fraction as Fr
def rank_mod(rows, p):
    rows = [list(r) for r in rows]; rk = 0; n = len(rows[0])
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
def kernel(A, p):
    """basis of ker A by brute force over F_p^4 (p small)"""
    return [v for v in itertools.product(range(p), repeat=4) if not any(sum(a * x for a, x in zip(row, v)) % p for row in A)]
def T1():
    # R195 over F_2, exhaustive: all 4 x 4 matrices A with rank A <= 2 and rank(A + I) <= 2
    n = nd = 0
    for bits in range(1 << 16):
        A = [[(bits >> (4 * i + j)) & 1 for j in range(4)] for i in range(4)]
        if rank_mod(A, 2) > 2: continue
        A2 = [[A[i][j] ^ (i == j) for j in range(4)] for i in range(4)]
        if rank_mod(A2, 2) > 2: continue
        n += 1; nd += any(A[i][j] for i in range(4) for j in range(4) if i != j)
        assert rank_mod(A, 2) == 2 and rank_mod(A2, 2) == 2
        cols = lambda M: [list(c) for c in zip(*M)]
        assert rank_mod(cols(A) + cols(A2), 2) == 4                        # im A + im A' = F^4
        kA = kernel(A, 2); kA2 = kernel(A2, 2)
        assert len(kA) == 4 and len(kA2) == 4 and set(kA) & set(kA2) == {(0, 0, 0, 0)}
        imA2 = set(tuple(sum(A2[i][j] * v[j] for j in range(4)) % 2 for i in range(4)) for v in itertools.product(range(2), repeat=4))
        assert set(kA) == imA2                                             # diag(tau) ker A = im A' (tau = 1)
    print("T1 R195 over F_2, exhaustive (tau = (1,1,1,1)): %d pairs with rank A, rank A' <= 2, of which %d with A not diagonal;"
          " all conclusions hold" % (n, nd))
    assert nd > 0
    rnd = random.Random(5); n = 0; p = 3
    while n < 300:
        P = [[rnd.randrange(p) for _ in range(2)] for _ in range(4)]; Q = [[rnd.randrange(p) for _ in range(4)] for _ in range(2)]
        A = [[sum(P[i][k] * Q[k][j] for k in range(2)) % p for j in range(4)] for i in range(4)]
        for tau in itertools.product(range(1, p), repeat=4):
            A2 = [[(A[i][j] + (tau[i] if i == j else 0)) % p for j in range(4)] for i in range(4)]
            if rank_mod(A2, p) > 2: continue
            n += 1
            assert rank_mod(A, p) == 2 and rank_mod(A2, p) == 2
            kA = kernel(A, p)
            imA2 = set(tuple(sum(A2[i][j] * v[j] for j in range(4)) % p for i in range(4)) for v in itertools.product(range(p), repeat=4))
            assert set(tuple(tau[i] * v[i] % p for i in range(4)) for v in kA) == imA2
    print("T1 R195 over F_3: 300 sampled pairs (A = P Q of rank <= 2, all tau in {1,2}^4 with rank(A + diag tau) <= 2): conclusions hold")
    # F100 family over Q and the remark on characteristic 2
    ok = True
    for a, b in [(Fr(1), Fr(1)), (Fr(2), Fr(-3)), (Fr(1, 3), Fr(5))]:
        tau = [a, b, -a / (1 + a), -b / (1 + b)]
        A2 = [[Fr(1) * ((i % 2) == (j % 2)) + (tau[i] if i == j else 0) for j in range(4)] for i in range(4)]
        # rank over Q by fraction elimination
        M = [r[:] for r in A2]; rk = 0
        for c in range(4):
            s = next((i for i in range(rk, 4) if M[i][c] != 0), None)
            if s is None: continue
            M[rk], M[s] = M[s], M[rk]
            for i in range(4):
                if i != rk and M[i][c] != 0:
                    f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
            rk += 1
        ok = ok and rk == 2
    print("T1 F100 family A = [[I,I],[I,I]], tau = (a, b, -a/(1+a), -b/(1+b)) over Q: rank(A + diag tau) = 2:", ok); assert ok
    A = [[1,1,0,0],[0,0,0,0],[0,0,1,0],[0,0,0,0]]; A2 = [[A[i][j] ^ (i == j) for j in range(4)] for i in range(4)]
    print("T1 over F_2: non-diagonal idempotent A of rank", rank_mod(A, 2), "with rank(A + I) =", rank_mod(A2, 2),
          "(full-support difference in characteristic 2)")

def T2():
    # round 811: a multilinear polynomial of degree <= r over F_2 vanishes identically iff it vanishes on the points of weight <= r
    m, r = 5, 2
    monos = [S for k in range(r + 1) for S in itertools.combinations(range(m), k)]
    pts = [S for k in range(r + 1) for S in itertools.combinations(range(m), k)]
    bad = 0
    for bits in range(1, 1 << len(monos)):
        poly = [monos[i] for i in range(len(monos)) if (bits >> i) & 1]
        if all(sum(1 for S in poly if set(S) <= set(P)) % 2 == 0 for P in pts): bad += 1
    print("T2 round 811: nonzero multilinear polynomials of degree <= 2 in 5 variables over F_2 vanishing on all points of"
          " weight <= 2: %d of %d" % (bad, (1 << len(monos)) - 1)); assert bad == 0
    print("   (x1 x2 x3 vanishes on all points of weight <= 2: the degree bound is needed)")

def T3():
    # deletion inequality Q(T) <= Q(T - slice) + 1 over F_2 on random 3 x 3 x 3 tensors, Q by the functional criterion
    vecs = list(range(1, 8))
    def indep(vs):
        span = {0}
        for v in vs:
            if v in span: return False
            span |= {s ^ v for s in span}
        return True
    def Q(T):   # T[g][v][w] in {0,1}
        if not any(T[g][v][w] for g in range(3) for v in range(3) for w in range(3)): return 0
        tab = [[0] * 8 for _ in range(8)]
        for x in range(8):
            for z in range(8):
                n = 0
                for g in range(3):
                    s = 0
                    for v in range(3):
                        if (x >> v) & 1:
                            for w in range(3):
                                if (z >> w) & 1: s ^= T[g][v][w]
                    n |= s << g
                tab[x][z] = n
        best = 1
        # Q >= 2: x1, x2, z1, z2 and k != 0 with N12, N21 in {0, k}, and two functionals with phi_l(N_ii) = delta, phi_l(N_ij) = 0:
        # equivalently N11, N22 independent modulo span(N12, N21)
        for x1, x2 in itertools.permutations(vecs, 2):
            for z1, z2 in itertools.permutations(vecs, 2):
                n11, n22, n12, n21 = tab[x1][z1], tab[x2][z2], tab[x1][z2], tab[x2][z1]
                off = {0, n12, n21, n12 ^ n21}
                if n11 in off or n22 in off or (n11 ^ n22) in off: continue
                best = 2; break
            if best == 2: break
        if best < 2: return 1
        for x1, x2, x3 in itertools.permutations(vecs, 3):
            if x1 > x2 or x2 > x3: continue
            for zs in itertools.permutations(vecs, 3):
                xs = (x1, x2, x3)
                if any(tab[xs[i]][zs[j]] for i in range(3) for j in range(3) if i != j): continue
                if indep([tab[xs[i]][zs[i]] for i in range(3)]): return 3
        return 2
    rnd = random.Random(7); hist = {}; t = time.time()
    unit = [[[int(g == v == w) for w in range(3)] for v in range(3)] for g in range(3)]
    assert Q(unit) == 3
    for trial in range(120):
        dens = rnd.choice([0.2, 0.35, 0.5])
        T = [[[int(rnd.random() < dens) for w in range(3)] for v in range(3)] for g in range(3)]
        if trial % 3 == 0:   # plant the unit tensor to get large Q
            T = [[[T[g][v][w] if not (g == v == w) and len({g, v, w}) == 3 and rnd.random() < 0.3 else int(g == v == w) for w in range(3)] for v in range(3)] for g in range(3)]
        q = Q(T)
        for leg in range(3):
            for val in range(3):
                T2 = [[[0 if (g, v, w)[leg] == val else T[g][v][w] for w in range(3)] for v in range(3)] for g in range(3)]
                q2 = Q(T2); assert q <= q2 + 1 and q2 <= q, (T, leg, val, q, q2)
                hist[(q, q2)] = hist.get((q, q2), 0) + 1
    print("T3 deletion inequality over F_2, 120 random 3 x 3 x 3 tensors, all 9 slice deletions: holds; (Q, Q after deletion) counts:",
          dict(sorted(hist.items())), "(%.0f s)" % (time.time() - t))

if __name__ == '__main__':
    T1(); T2(); T3()
