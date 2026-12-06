#!/usr/bin/env python3
"""Audit run 56: R237 / R238 (proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md). Standard library only.
modes:
  cex     counterexamples to the span criterion R237 (ii) as stated, and to its corollary
  random  R238 on random integer tensors: prediction from flattening ranks versus an explicit
          witness built as in the (repaired) proof, or versus the absence of square classes
  norm    norm forms of cubic fields have no rational zero (small box), threshold-3 lemma
"""
import sys, random, itertools
from fractions import Fraction as Fr
from math import isqrt

def rank(M):
    M = [[Fr(a) for a in r] for r in M]; rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def perm(T, order):
    """T[i][j][k] with axes (a,b,c); return tensor with axes permuted so that new axis m is old order[m]."""
    dims = (len(T), len(T[0]), len(T[0][0]))
    nd = [dims[o] for o in order]
    R = [[[0] * nd[2] for _ in range(nd[1])] for _ in range(nd[0])]
    for idx in itertools.product(*[range(d) for d in dims]):
        new = [idx[o] for o in order]
        R[new[0]][new[1]][new[2]] = T[idx[0]][idx[1]][idx[2]]
    return R

def flat_ranks(T):
    na, nb, nc = len(T), len(T[0]), len(T[0][0])
    fa = [[T[i][j][k] for j in range(nb) for k in range(nc)] for i in range(na)]
    fb = [[T[i][j][k] for i in range(na) for k in range(nc)] for j in range(nb)]
    fc = [[T[i][j][k] for i in range(na) for j in range(nb)] for k in range(nc)]
    return rank(fa), rank(fb), rank(fc)

def slice_vec(T, x, c):          # T(x) c in F^{n_b}
    return [sum(x[i] * T[i][j][k] * c[k] for i in range(len(T)) for k in range(len(c))) for j in range(len(T[0]))]

def restrict(T, A, B, C):        # 2x2x2
    return [[[sum(A[a][i] * B[b][j] * C[c][k] * T[i][j][k]
                  for i in range(len(T)) for j in range(len(T[0])) for k in range(len(T[0][0])))
              for c in range(2)] for b in range(2)] for a in range(2)]

def hyperdet(S):                 # discriminant of det(s M0 + t M1)
    M0, M1 = S
    d0 = M0[0][0] * M0[1][1] - M0[0][1] * M0[1][0]
    d1 = M1[0][0] * M1[1][1] - M1[0][1] * M1[1][0]
    mid = M0[0][0] * M1[1][1] + M1[0][0] * M0[1][1] - M0[0][1] * M1[1][0] - M1[0][1] * M0[1][0]
    return mid * mid - 4 * d0 * d1

def is_sq(n):
    return n > 0 and isqrt(n) ** 2 == n

def rv(n, rng, lo=-2, hi=2):
    return [rng.randint(lo, hi) for _ in range(n)]

def span_dim(T, rng):
    na, nb, nc = len(T), len(T[0]), len(T[0][0])
    best = 0
    for _ in range(5):
        x, c = rv(na, rng, -5, 5), rv(nc, rng, -5, 5)
        vecs = [slice_vec(T, x, e) for e in itertools.chain(*[[[int(i == k) for i in range(nc)]] for k in range(nc)])]
        vecs += [slice_vec(T, [int(i == k) for i in range(na)], c) for k in range(na)]
        best = max(best, rank(vecs))
    return best

def witness(T, rng, tries=400):
    """explicit witness as in R237: returns (A,B,C,P) with Det = P^2 != 0, or None. Role b = second axis."""
    na, nb, nc = len(T), len(T[0]), len(T[0][0])
    for _ in range(tries):
        x, y, c1, c2 = rv(na, rng), rv(na, rng), rv(nc, rng), rv(nc, rng)
        v, p, q = slice_vec(T, x, c2), slice_vec(T, x, c1), slice_vec(T, y, c2)
        if rank([v, p, q]) < 3: continue
        i0 = next(i for i in range(nb) if v[i] != 0)
        basis = []
        for j in range(nb):
            if j != i0:
                b = [0] * nb; b[j] = v[i0]; b[i0] = -v[j]; basis.append(b)
        for b1, b2 in itertools.combinations(basis, 2):
            dot = lambda u, w: sum(a * b for a, b in zip(u, w))
            P = dot(b1, p) * dot(b2, q) - dot(b2, p) * dot(b1, q)
            if P != 0:
                S = restrict(T, [x, y], [b1, b2], [c1, c2])
                assert hyperdet(S) == P * P, "witness identity fails"
                return ([x, y], [b1, b2], [c1, c2], P)
        raise AssertionError("Lemma 2 fails: v, p, q independent but P = 0 on a basis of v^perp")
    return None

def classes(T, rng, n=300):
    """square classes of nonzero Det over random integer restrictions: returns (#nonzero, #square)."""
    na, nb, nc = len(T), len(T[0]), len(T[0][0]); nz = sq = 0
    for _ in range(n):
        S = restrict(T, [rv(na, rng), rv(na, rng)], [rv(nb, rng), rv(nb, rng)], [rv(nc, rng), rv(nc, rng)])
        d = hyperdet(S)
        if d != 0: nz += 1
        if is_sq(d): sq += 1
    return nz, sq

def mode_cex():
    rng = random.Random(1)
    I3 = [[int(i == j) for j in range(3)] for i in range(3)]
    Z3 = [[0] * 3 for _ in range(3)]
    for name, T in (("e_1 (x) I_3, format 1 x 3 x 3", [I3]),
                    ("slices I_3, 0, format 2 x 3 x 3", [I3, Z3]),
                    ("slices I_3, I_3 (T(x) = (x_1 + x_2) I_3), 2 x 3 x 3", [I3, I3])):
        fr = flat_ranks(T)
        sd = span_dim(T, rng)
        nz, sq = classes(T, rng, 2000) if len(T) >= 1 else (0, 0)
        w = witness(T, rng, 2000)
        print(f"{name}: flattening ranks {fr}, span dim T(x)F^nc + T(F^na)c = {sd}, invertible slice: yes, "
              f"nonzero Det in 2000 restrictions: {nz}, witness (v,p,q independent): {'found' if w else 'none'}")
    # role-c analogue: span >= 3 but c-flattening rank 1 (generic slice rank 1)
    T = [[[int(j == i), 0] for j in range(3)] for i in range(3)]   # T = sum_i e_i (x) e_i (x) e_1
    print("sum_i e_i (x) e_i (x) e_1 (3 x 3 x 2): flattening ranks", flat_ranks(T), "span dim", span_dim(T, rng),
          "nonzero Det:", classes(T, rng, 2000)[0])

def mode_random(N):
    rng = random.Random(2026)
    stats = {}
    for fmt in ((2, 2, 2), (2, 3, 2), (3, 2, 2), (2, 2, 3), (2, 3, 3), (3, 3, 3), (2, 4, 2), (3, 3, 2), (2, 2, 4)):
        for trial in range(N):
            dens = rng.choice((0.3, 0.5, 0.8))
            T = [[[rng.choice((-1, 1, 2)) if rng.random() < dens else 0 for _ in range(fmt[2])]
                  for _ in range(fmt[1])] for _ in range(fmt[0])]
            if trial % 3 == 0:      # force degenerate cores: replace a slice by a combination, or zero one
                T[-1] = [[T[0][j][k] * 2 for k in range(fmt[2])] for j in range(fmt[1])]
            r = flat_ranks(T)
            if min(r) <= 1:
                kind = "some r_i <= 1"
                nz, sq = classes(T, rng, 200)
                assert nz == 0, (T, r)
            elif max(r) >= 3:
                kind = "side >= 3"
                ok = False
                for order in itertools.permutations(range(3)):
                    if r[order[1]] >= 3:
                        w = witness(perm(T, order), rng)
                        if w: ok = True; break
                assert ok, ("no witness", T, r)
            else:
                kind = "core (2,2,2)"
                nz, sq = classes(T, rng, 300)
                # all nonzero Det lie in one class: either all squares or none
                assert sq in (0, nz), (T, nz, sq)
                kind += " square" if (nz and sq == nz) else (" nonsquare" if nz else " Det = 0")
            stats[(fmt, kind)] = stats.get((fmt, kind), 0) + 1
    for k in sorted(stats): print(k, stats[k])
    print("all assertions passed")

def mode_norm():
    # N(x + y t + z t^2) for t^3 = 2: x^3 + 2 y^3 + 4 z^3 - 6 x y z ; cyclic cubic t^3 - 3 t + 1: computed as a determinant
    def mult_matrix(f, v):   # f = (f0, f1, f2): t^3 = f0 + f1 t + f2 t^2 ; matrix of multiplication by v
        cols = []; w = list(v)
        for _ in range(3):
            cols.append(w[:]); w = [f[0] * w[2], w[0] + f[1] * w[2], w[1] + f[2] * w[2]]
        return cols
    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    for name, f in (("Q(cbrt 2)", (2, 0, 0)), ("x^3 - 3x + 1", (-1, 3, 0)), ("Q(sqrt 2) x Q: x^3 - 2x", (0, 2, 0))):
        zeros = sum(1 for v in itertools.product(range(-12, 13), repeat=3) if any(v) and det3(mult_matrix(f, v)) == 0)
        print(f"{name}: nonzero integer points in [-12,12]^3 with norm 0: {zeros}")

if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "cex"
    if m == "cex": mode_cex()
    elif m == "random": mode_random(int(sys.argv[2]) if len(sys.argv) > 2 else 60)
    elif m == "norm": mode_norm()
