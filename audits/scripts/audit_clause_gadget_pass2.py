#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 299): proofs/CLAUSE_GADGET_CLAUDE.md (R200), Step 3: Q(X) <= 2.
New angle: (1) the determinant identity behind the auditor's second proof,
    det M(alpha, beta, gamma) = alpha * gamma * (beta * [s', r', t'] + gamma * [s', v', t']),
checked on random inputs over every field below; (2) an exact decision of "X restricts to <3>"
over F_q for prime powers q (pass 1 had primes only; GF(4) was left open), by a method different
from pass 1 and from the hand proofs:
  X restricts to <3>  iff  for some surjective C : F^4 -> F^3 the space S C^T (S = span of the three
  leg-1 slices of X) is spanned by three rank-one matrices l_i rho_i^T with (l_i) independent and
  (rho_i) independent.  The condition is invariant under C -> g C, g in GL_3, so C runs over the
  (q^4 - 1)/(q - 1) reduced row echelon matrices of rank 3 only; for each, all q^2 + q + 1 points of
  P(S) are listed and the rank-one ones collected.
Modes: 0 = X; 1 = X without c5 (control, must admit); 2 = X plus the cell c (x) u (x) v (control,
must admit); 3 = three disjoint cells (control).  Standard library only.
usage: audit_clause_gadget_pass2.py q [q ...]
"""
import sys, itertools, random
sys.dont_write_bytecode = True

class GF:
    def __init__(s, q):
        s.q = q
        p = next(p for p in range(2, q + 1) if q % p == 0); k = 0; m = 1
        while m < q: m *= p; k += 1
        assert m == q; s.p, s.k = p, k
        dig = lambda a: [(a // p ** i) % p for i in range(k)]
        und = lambda d: sum(x * p ** i for i, x in enumerate(d))
        def polmul(a, b, mod):
            r = [0] * (2 * k - 1)
            for i, x in enumerate(dig(a)):
                for j, y in enumerate(dig(b)): r[i + j] = (r[i + j] + x * y) % p
            for i in range(2 * k - 2, k - 1, -1):          # reduce by x^k = -(mod low part)
                c = r[i]; r[i] = 0
                for j in range(k): r[i - k + j] = (r[i - k + j] - c * mod[j]) % p
            return und(r[:k])
        s.add = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        s.neg = [und([(-x) % p for x in dig(a)]) for a in range(q)]
        if k == 1:
            s.mul = [[a * b % p for b in range(q)] for a in range(q)]
        else:
            for low in itertools.product(range(p), repeat=k):  # monic x^k + low; need a field
                mul = [[polmul(a, b, low) for b in range(q)] for a in range(q)]
                if all(sum(1 for b in range(q) if mul[a][b] == 1) == 1 for a in range(1, q)): break
            else: raise ValueError
            s.mul = mul
        s.inv = [None] + [next(b for b in range(q) if s.mul[a][b] == 1) for a in range(1, q)]
        # field axioms spot check: distributivity and associativity on all triples for small q
        if q <= 16:
            for a in range(q):
                for b in range(q):
                    for c in range(q):
                        assert s.mul[a][s.add[b][c]] == s.add[s.mul[a][b]][s.mul[a][c]]
                        assert s.mul[a][s.mul[b][c]] == s.mul[s.mul[a][b]][c]
    def det3(s, M):
        m, a, n = s.mul, s.add, s.neg
        def d2(x, y, z, w): return a[m[x][w]][n[m[y][z]]]
        t0 = m[M[0][0]][d2(M[1][1], M[1][2], M[2][1], M[2][2])]
        t1 = m[M[0][1]][d2(M[1][0], M[1][2], M[2][0], M[2][2])]
        t2 = m[M[0][2]][d2(M[1][0], M[1][1], M[2][0], M[2][1])]
        return a[a[t0][n[t1]]][t2]
    def lin(s, coeffs, vecs):
        r = [0, 0, 0]
        for c, v in zip(coeffs, vecs):
            if c: r = [s.add[x][s.mul[c][y]] for x, y in zip(r, v)]
        return r
    def norm(s, v):
        i = next(i for i, x in enumerate(v) if x); c = s.inv[v[i]]
        return tuple(s.mul[c][x] for x in v)

Y, W, U = 0, 1, 2          # leg 2: y = e13, w = e7, u = p6
Sx, R, T, V = 0, 1, 2, 3   # leg 3: s = e14, r = p4, t = e5, v = p7
MODES = {
    0: [[(Y, Sx)], [(W, R), (Y, T)], [(U, T), (W, V)]],
    1: [[(Y, Sx)], [(W, R)], [(U, T), (W, V)]],
    2: [[(Y, Sx)], [(W, R), (Y, T)], [(U, T), (W, V), (U, V)]],
    3: [[(Y, Sx)], [(W, R)], [(U, T)]],
}

def rref_rank3(q):
    """all 3 x 4 reduced row echelon matrices of rank 3, as lists of 4 columns in F^3."""
    for j in range(4):
        piv = [c for c in range(4) if c != j]
        for free in itertools.product(range(q), repeat=j):      # rows 0..j-1 have their pivot left of j
            cols = [[0, 0, 0] for _ in range(4)]
            for i, c in enumerate(piv): cols[c][i] = 1
            for i, x in enumerate(free): cols[j][i] = x
            yield cols

def admits(F, slices, cols):
    q = F.q; pts = []
    for co in itertools.product(range(q), repeat=3):
        if not any(co) or co[next(i for i in range(3) if co[i])] != 1: continue
        M = [[0, 0, 0] for _ in range(3)]
        for c, sl in zip(co, slices):
            if c:
                for (row, col) in sl: M[row] = [F.add[x][F.mul[c][y]] for x, y in zip(M[row], cols[col])]
        rows = [r for r in M if any(r)]
        if not rows: continue
        rho = F.norm(rows[0])
        l = []; ok = True
        for r in M:                                             # every row a multiple of rho ?
            if not any(r): l.append(0); continue
            i = next(i for i, x in enumerate(rho) if x)
            c = F.mul[r[i]][F.inv[rho[i]]]
            if [F.mul[c][x] for x in rho] != list(r): ok = False; break
            l.append(c)
        if ok: pts.append((F.norm(l), rho))
    for tr in itertools.combinations(pts, 3):
        if F.det3([list(x[0]) for x in tr]) and F.det3([list(x[1]) for x in tr]): return True
    return False

def main():
    rng = random.Random(299)
    for q in map(int, sys.argv[1:]):
        F = GF(q)
        for _ in range(2000):                                   # determinant identity
            s_, r_, t_, v_ = ([rng.randrange(q) for _ in range(3)] for _ in range(4))
            al, be, ga = (rng.randrange(q) for _ in range(3))
            M = [F.lin([al, be], [s_, t_]), F.lin([be, ga], [r_, v_]), F.lin([ga], [t_])]
            p_ = F.det3([s_, r_, t_]); q_ = F.det3([s_, v_, t_])
            rhs = F.mul[F.mul[al][ga]][F.add[F.mul[be][p_]][F.mul[ga][q_]]]
            assert F.det3(M) == rhs
            if p_: assert F.det3([t_, r_, s_]) != 0             # t', r' independent when p != 0
        out = []
        for mode in (0, 1, 2, 3):
            n = 0; tot = 0
            for cols in rref_rank3(q):
                tot += 1; n += admits(F, MODES[mode], cols)
            out.append("mode %d: %d of %d" % (mode, n, tot))
        print("q=%d (p=%d, k=%d): determinant identity 2000 random OK; classes of C admitting a restriction to <3>: %s"
              % (q, F.p, F.k, "; ".join(out)), flush=True)

main()
