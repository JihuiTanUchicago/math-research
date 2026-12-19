#!/usr/bin/env python3
"""Audit run 301, pass 2 of papers/term_rank_char2.tex (new parts: Theorem thm:charp, Proposition
prop:groupalg; new test of Theorem thm:nu1).  Python 3 standard library only.
Modes:
  charp     the identity behind Theorem thm:charp, as an identity of integers reduced mod p
  groupalg  Proposition prop:groupalg for all (p, m), m even, m | p - 1, p <= 19
  cube      Theorem thm:nu1, full even cube: Q = 2 iff char != 2 and alpha beta gamma delta is a nonzero square,
            decided by exhaustive search for a decomposition into two rank-one tensors over F_2, F_3, F_4, F_5,
            F_7, F_9
"""
import sys, itertools, random
from itertools import permutations, product, combinations

def sgn(p):
    s = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]: s = -s
    return s

def det(M):
    q = len(M)
    t = 0
    for p in permutations(range(q)):
        v = sgn(p)
        for i in range(q): v *= M[i][p[i]]
        t += v
    return t

def Det3(S, q):
    """Cayley's first hyperdeterminant of a q x q x q array given as a function S(i, j, k)."""
    perms = [(p, sgn(p)) for p in permutations(range(q))]
    t = 0
    for s2, e2 in perms:
        for s3, e3 in perms:
            v = e2 * e3
            for i in range(q):
                v *= S(i, s2[i], s3[i])
                if v == 0: break
            t += v
    return t

def mode_charp():
    rng = random.Random(301)
    for p, q, fmt, trials in [(3, 2, (2, 3, 3), 60), (3, 3, (2, 3, 4), 25), (3, 3, (3, 4, 3), 12),
                              (5, 3, (2, 3, 3), 25), (5, 2, (3, 2, 3), 60), (2, 3, (3, 4, 3), 12)]:
        n1, n2, n3 = fmt
        bad_full = bad_thm = bad_inj = bad_ctrl = 0
        for _ in range(trials):
            T = [[[rng.randrange(-2, 3) for _ in range(n3)] for _ in range(n2)] for _ in range(n1)]
            A1 = [[rng.randrange(-2, 3) for _ in range(n1)] for _ in range(q)]
            A2 = [[rng.randrange(-2, 3) for _ in range(n2)] for _ in range(q)]
            A3 = [[rng.randrange(-2, 3) for _ in range(n3)] for _ in range(q)]
            S = [[[sum(A1[i][a] * A2[j][b] * A3[k][c] * T[a][b][c] for a in range(n1) for b in range(n2)
                       for c in range(n3)) for k in range(q)] for j in range(q)] for i in range(q)]
            lhs = Det3(lambda i, j, k: S[i][j][k], q)
            d2 = {J: det([[A2[i][j] for j in J] for i in range(q)]) for J in combinations(range(n2), q)}
            d3 = {J: det([[A3[i][j] for j in J] for i in range(q)]) for J in combinations(range(n3), q)}
            full = thm = inj = ctrl = 0
            for phi in product(range(n1), repeat=q):
                c = 1
                for i in range(q): c *= A1[i][phi[i]]
                if c == 0: continue
                inner = 0
                for J2 in d2:
                    for J3 in d3:
                        if d2[J2] == 0 or d3[J3] == 0: continue
                        inner += d2[J2] * d3[J3] * Det3(lambda i, j, k: T[phi[i]][J2[j]][J3[k]], q)
                m = max(phi.count(a) for a in set(phi))
                full += c * inner
                if m < p: thm += c * inner
                if m == 1: inj += c * inner
                if m < p - 1: ctrl += c * inner      # threshold lowered by one (control)
            bad_full += (lhs != full)
            bad_thm += ((lhs - thm) % p != 0)
            bad_inj += ((lhs - inj) % p != 0)
            bad_ctrl += ((lhs - ctrl) % p != 0)
        print("p = %d, q = %d, format %s, %d instances: identity over Z with all phi fails %d; mod p with fibres < p "
              "fails %d; control injective phi only fails %d; control fibres < p - 1 fails %d"
              % (p, q, fmt, trials, bad_full, bad_thm, bad_inj, bad_ctrl))

def has_complete_mapping(m):
    used_b = [False] * m; used_c = [False] * m
    def rec(a):
        if a == m: return True
        for b in range(m):
            c = (a + b) % m
            if not used_b[b] and not used_c[c]:
                used_b[b] = used_c[c] = True
                if rec(a + 1): return True
                used_b[b] = used_c[c] = False
        return False
    return rec(0)

def mode_groupalg():
    for p in [3, 5, 7, 11, 13, 17, 19]:
        for m in range(2, p, 2):
            if (p - 1) % m: continue
            w = next(x for x in range(1, p) if pow(x, m, p) == 1 and all(pow(x, e, p) != 1 for e in range(1, m)))
            minv = pow(m, p - 2, p)
            ok = True
            for i in range(m):
                for j in range(m):
                    for k in range(m):
                        v = sum(pow(w, i * a + j * b, p) * minv * pow(w, (-k * (a + b)) % m, p)
                                for a in range(m) for b in range(m)) % p
                        if v != (m % p if i == j == k else 0): ok = False
            # the m - 1 cells of the proof
            cells = [(a, a, (2 * a) % m) for a in range(m // 2)] + [(a, a + 1, (2 * a + 1) % m) for a in range(m // 2, m - 1)]
            match = len(cells) == m - 1 and all(len(set(c[f] for c in cells)) == m - 1 for f in range(3)) \
                and all((c[0] + c[1] - c[2]) % m == 0 for c in cells)
            # nu^(p)_f = m witnesses of the proof
            c3 = [(a, a, (2 * a) % m) for a in range(m)]
            c1 = [(0, b, b) for b in range(m)]
            c2 = [(a, 0, a) for a in range(m)]
            def mult(cs, f): return max(sum(1 for c in cs if c[f] == v) for v in range(m))
            def dist(cs, f): return len(set(c[f] for c in cs)) == len(cs)
            wit = (dist(c3, 0) and dist(c3, 1) and mult(c3, 2) == 2 and dist(c1, 1) and dist(c1, 2) and mult(c1, 0) == m
                   and m <= p - 1 and dist(c2, 0) and dist(c2, 2) and mult(c2, 1) == m)
            cm = has_complete_mapping(m) if m <= 12 else None
            print("p = %2d, m = %2d: (A x A x B)T = m<m>: %s; m - 1 matching of the proof valid: %s; witnesses of nu^(p)_f = m "
                  "valid (multiplicity 2 for f = 3, m for f = 1, 2): %s; complete mapping exists (exhaustive): %s"
                  % (p, m, ok, match, wit, cm))
    print("controls, odd m: complete mapping exists for m = 3, 5, 7, 9:", [has_complete_mapping(m) for m in (3, 5, 7, 9)])

def make_field(q):
    if q in (2, 3, 5, 7):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q == 4:   # F_2[x]/(x^2 + x + 1), element a0 + 2 a1
        def mu(a, b):
            a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
            c0 = a0 * b0 + a1 * b1; c1 = a0 * b1 + a1 * b0 + a1 * b1
            return (c0 % 2) + 2 * (c1 % 2)
        return [[a ^ b for b in range(4)] for a in range(4)], [[mu(a, b) for b in range(4)] for a in range(4)]
    if q == 9:   # F_3[x]/(x^2 + 1), element a0 + 3 a1
        def ad(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
        def mu(a, b):
            a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
            return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
        return [[ad(a, b) for b in range(9)] for a in range(9)], [[mu(a, b) for b in range(9)] for a in range(9)]

def mode_cube():
    for q in [2, 3, 4, 5, 7, 9]:
        add, mul = make_field(q)
        neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
        char2 = add[1][1] == 0
        squares = set(mul[a][a] for a in range(1, q))
        vecs = [v for v in product(range(q), repeat=2) if v != (0, 0)]
        R = set()
        for u in vecs:
            for v in vecs:
                for w in vecs:
                    R.add(tuple(mul[mul[u[i]][v[j]]][w[k]] for i in range(2) for j in range(2) for k in range(2)))
        Rl = list(R)
        mism = n2 = n = 0
        for al, be, ga, de in product(range(1, q), repeat=4):
            if al != 1: continue          # scaling T by c multiplies the product by c^4, a square
            T = [0] * 8
            T[0] = al; T[3] = be; T[5] = ga; T[6] = de      # e000, e011, e101, e110
            found = False
            for r in Rl:
                if tuple(add[T[x]][neg[r[x]]] for x in range(8)) in R:
                    found = True; break
            prod4 = mul[mul[al][be]][mul[ga][de]]
            pred = (not char2) and prod4 in squares
            n += 1; n2 += found; mism += (found != pred)
        print("F_%d: %d rank-one tensors; %d even cubes (alpha = 1): rank <= 2 for %d; disagreements with the criterion "
              "of Theorem thm:nu1: %d" % (q, len(R), n, n2, mism))

if __name__ == "__main__":
    {"charp": mode_charp, "groupalg": mode_groupalg, "cube": mode_cube}[sys.argv[1]]()
