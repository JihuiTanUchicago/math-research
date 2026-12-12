#!/usr/bin/env python3
"""Second AI audit, run 166 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 593 to 599
(Chow rank sandwich, permanent characterization, Glynn, derivative bound, R118, reformulation of Q(T_H)).
Independent of the author's SAT scripts r594 to r599 (not read).

  python3 audits/scripts/audit_slice_strength_fq_r593_599.py perm     block-trilinear part = permanent; Glynn mod p
  python3 audits/scripts/audit_slice_strength_fq_r593_599.py chow     Chow(f_T) vs R(T), ALL 2x2x2 tensors over F_2
  python3 audits/scripts/audit_slice_strength_fq_r593_599.py q        Q(T_H) by the round 599 reformulation
Standard library only."""
import sys, itertools, random

# ---------------- perm
def test_perm():
    rng = random.Random(1); bad = tot = 0
    for p in (2, 3, 5, 7):
        for trial in range(40):
            n = (2, 2, 2)
            # rows j = 0..2: (alpha_j, beta_j, gamma_j), each a vector in F_p^2
            M = [[[rng.randrange(p) for _ in range(2)] for k in range(3)] for j in range(3)]
            # full expansion of prod_j (alpha_j(a) + beta_j(b) + gamma_j(c)) as dict on monomials of 6 variables
            poly = {(): 1}
            for j in range(3):
                lin = {(k * 2 + i,): M[j][k][i] for k in range(3) for i in range(2)}
                new = {}
                for m1, c1 in poly.items():
                    for m2, c2 in lin.items():
                        m = tuple(sorted(m1 + m2)); new[m] = (new.get(m, 0) + c1 * c2) % p
                poly = new
            tri = {}
            for m, c in poly.items():
                if [v // 2 for v in m] == [0, 1, 2]: tri[(m[0], m[1] - 2, m[2] - 4)] = c % p
            perm = {}
            for s in itertools.permutations(range(3)):      # block k taken from row s[k]
                for i in itertools.product(range(2), repeat=3):
                    perm[i] = (perm.get(i, 0) + M[s[0]][0][i[0]] * M[s[1]][1][i[1]] * M[s[2]][2][i[2]]) % p
            tot += 1
            if any(tri.get(i, 0) != perm[i] for i in perm): bad += 1
            if p != 2:
                inv4 = pow(4, -1, p); gl = {}
                for d in itertools.product((1, -1), repeat=2):
                    dl = (1,) + d; sg = dl[0] * dl[1] * dl[2]
                    fac = [[sum(dl[j] * M[j][k][i] for j in range(3)) % p for i in range(2)] for k in range(3)]
                    for i in itertools.product(range(2), repeat=3):
                        gl[i] = (gl.get(i, 0) + sg * fac[0][i[0]] * fac[1][i[1]] * fac[2][i[2]]) % p
                if any(gl[i] * inv4 % p != perm[i] for i in perm): bad += 1
    print("perm: %d random triples of linear forms over F_2, F_3, F_5, F_7; block-trilinear part != permanent or "
          "Glynn (4 rank-one terms, p odd) != permanent: %d" % (tot, bad))

# ---------------- chow (F_2, format 2x2x2, formal cubic polynomials in 6 variables)
MONO = {m: i for i, m in enumerate(itertools.combinations_with_replacement(range(6), 3))}
def prod3(l1, l2, l3):
    r = 0
    for a in l1:
        for b in l2:
            for c in l3:
                r ^= 1 << MONO[tuple(sorted((a, b, c)))]
    return r
def test_chow():
    lins = [tuple(i for i in range(6) if m >> i & 1) for m in range(1, 64)]
    P = set()
    for a, b, c in itertools.combinations_with_replacement(range(63), 3):
        P.add(prod3(lins[a], lins[b], lins[c]))
    P.discard(0)
    # tensors as 8-bit masks over cells (i,j,k); f_T polynomial mask
    def fT(t):
        r = 0
        for cell in range(8):
            if t >> cell & 1:
                i, j, k = cell >> 2 & 1, cell >> 1 & 1, cell & 1
                r ^= 1 << MONO[(i, 2 + j, 4 + k)]
        return r
    r1 = set()
    for a in range(1, 4):
        for b in range(1, 4):
            for c in range(1, 4):
                t = 0
                for cell in range(8):
                    i, j, k = cell >> 2 & 1, cell >> 1 & 1, cell & 1
                    if (a >> i & 1) and (b >> j & 1) and (c >> k & 1): t |= 1 << cell
                r1.add(t)
    rank = {0: 0}; frontier = {0}; level = 0
    while len(rank) < 256:
        level += 1
        new = {t ^ u for t in frontier for u in r1 if t ^ u not in rank}
        for t in new: rank[t] = level
        frontier = new
    hist = {}; bad = 0
    for t in range(1, 256):
        f = fT(t)
        if f in P: ch = 1
        elif any((f ^ p) in P for p in P): ch = 2
        else: ch = 3                     # Chow <= R <= 3 for 2x2x2 over F_2 (checked below)
        hist[(rank[t], ch)] = hist.get((rank[t], ch), 0) + 1
        if ch != rank[t]: bad += 1
    print("chow: %d products of three linear forms; max rank of 2x2x2 over F_2: %d" % (len(P), max(rank.values())))
    print("chow: (R, Chow) histogram over all 255 nonzero 2x2x2 tensors over F_2:", sorted(hist.items()),
          " Chow != R:", bad)

# ---------------- Q(T_H) by the reformulation: e_j^{(x)k} in span{ (x)_f u^f_{v_f(e)} : e in H }, j = 1..q
def in_span(vecs, targets, p):
    """vecs, targets: lists of tuples mod p; True iff every target in span(vecs)"""
    basis = {}
    def reduce(v):
        v = list(v)
        for piv, b in basis.items():
            if v[piv]:
                c = v[piv]
                v = [(x - c * y) % p for x, y in zip(v, b)]
        return v
    for v in vecs:
        v = reduce(v)
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = pow(v[piv], -1, p); v = [x * inv % p for x in v]
        for q, b in list(basis.items()):
            if b[piv]:
                c = b[piv]; basis[q] = [(x - c * y) % p for x, y in zip(b, v)]
        basis[piv] = v
    return all(not any(reduce(t)) for t in targets)

def tens(us):
    r = [1]
    for u in us: r = [a * b for a in r for b in u]
    return r

def q_at_least(parts, E, q, p):
    """parts: list of part sizes; E: list of k-tuples; is Q_{F_p}(T_H) >= q ?  (exhaustive over all u)"""
    k = len(parts)
    vecs = list(itertools.product(range(p), repeat=q))
    targets = [tens([[1 if i == j else 0 for i in range(q)]] * k) for j in range(q)]
    slots = [(f, v) for f in range(k) for v in range(parts[f])]
    for choice in itertools.product(vecs, repeat=len(slots)):
        u = dict(zip(slots, choice))
        ev = [[x % p for x in tens([u[(f, e[f])] for f in range(k)])] for e in E]
        if in_span(ev, targets, p): return True
    return False

def nu(E):
    for r in range(len(E), 0, -1):
        for sub in itertools.combinations(E, r):
            if all(len({e[f] for e in sub}) == r for f in range(len(E[0]))): return r
    return 0

def test_q():
    P = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    print("q: parity configuration P, nu = %d: Q_F2(T_P) >= 2: %s; Q_F3(T_P) >= 2: %s"
          % (nu(P), q_at_least([2, 2, 2], P, 2, 2), q_at_least([2, 2, 2], P, 2, 3)))
    # positive control: two disjoint edges
    print("q: positive control {000, 111}: Q_F2 >= 2: %s" % q_at_least([2, 2, 2], [(0, 0, 0), (1, 1, 1)], 2, 2))
    # k = 2 (R118 corollary (a)): all bipartite graphs on 2 + 2 and 2 + 3 vertices, F_2 and F_3, Q >= nu + 1 ?
    bad = tot = 0
    for parts, primes in (([2, 2], (2, 3)), ([2, 3], (2, 3)), ([3, 3], (2,))):
        cells = list(itertools.product(range(parts[0]), range(parts[1])))
        for mask in range(1, 1 << len(cells)):
            E = [c for i, c in enumerate(cells) if mask >> i & 1]
            n = nu(E)
            if n != 1: continue
            for p in primes:
                tot += 1
                if q_at_least(parts, E, 2, p): bad += 1; print("VIOLATION k=2", E, p)
    print("q: k = 2, all bipartite graphs with nu = 1 on parts (2,2), (2,3) over F_2, F_3 and (3,3) over F_2: "
          "%d cases, Q >= 2: %d" % (tot, bad))
    # k = 3 over F_2: all supports in [2]^3 with nu = 1 (C597 at k = 3 on the smallest format; the author used SAT)
    cells = list(itertools.product(range(2), repeat=3)); bad = tot = 0
    for mask in range(1, 256):
        E = [c for i, c in enumerate(cells) if mask >> i & 1]
        if nu(E) != 1: continue
        tot += 1
        if q_at_least([2, 2, 2], E, 2, 2): bad += 1; print("C597 fails", E)
    print("q: k = 3, all %d supports H in [2]^3 with nu = 1 over F_2: Q(T_H) >= 2 in %d cases" % (tot, bad))

if __name__ == "__main__":
    {"perm": test_perm, "chow": test_chow, "q": test_q}[sys.argv[1]]()
