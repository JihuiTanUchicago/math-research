#!/usr/bin/env python3
"""Second AI audit (run 33) of proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md (R119).
Independent tests, standard library only.
  D: the expansion (b) of Det(Y) over the integers (random A_f, C, T), k = 2, 3, q = 2, 3,
     and the vanishing of Det when q > m(T).
  A: Theorem A by exhaustion: tensors with m(T) = 1 of format 2x2x2xm (support in the
     intersecting family {000,011,101,110} x [m]) have no restriction to <2> over F_2, F_3
     (all triples of 2x2 matrices; C is eliminated by linear algebra).
  B: Theorem B on random 3-partite hypergraphs (classes of size 3): explicit restriction
     to <nu>, and exhaustive non-existence of <nu+1> over F_2 when nu = 1.
Usage: python3 audit_order4_subrank.py [seed]
"""
import itertools, random, sys
from itertools import product, permutations

def sgn(p):
    s = 1
    for i in range(len(p)):
        for j in range(i):
            if p[j] > p[i]: s = -s
    return s

def restrict(T, As, C, q, k):
    """T: dict (a_1..a_k,e)->coef ; As[f][j][a]; C[i][e]. Returns dict Y."""
    Y = {}
    for js in product(range(q), repeat=k):
        for i in range(q):
            s = 0
            for key, c in T.items():
                t = c * C[i][key[k]]
                for f in range(k):
                    t *= As[f][js[f]][key[f]]
                s += t
            Y[js + (i,)] = s
    return Y

def Det(Y, q, k):
    tot = 0
    perms = list(permutations(range(q)))
    for sig in product(perms, repeat=k):
        t = 1
        for s in sig: t *= sgn(s)
        for i in range(q):
            t *= Y[tuple(s[i] for s in sig) + (i,)]
            if t == 0: break
        tot += t
    return tot

def det(M):
    q = len(M)
    return sum(sgn(p) * __import__('math').prod(M[p[i]][i] for i in range(q)) for p in permutations(range(q)))

def Det_expansion(T, As, C, q, k):
    keys = list(T)
    tot = 0
    for ch in product(keys, repeat=q):
        t = 1
        for i in range(q): t *= C[i][ch[i][k]] * T[ch[i]]
        if t == 0: continue
        for f in range(k):
            M = [[As[f][j][ch[i][f]] for i in range(q)] for j in range(q)]
            t *= det(M)
        tot += t
    return tot

def mT(T, k):
    keys = [key for key, c in T.items() if c]
    best = 0
    def rec(S, start):
        nonlocal best
        best = max(best, len(S))
        for idx in range(start, len(keys)):
            x = keys[idx]
            if all(all(x[f] != y[f] for f in range(k)) for y in S):
                rec(S + [x], idx + 1)
    rec([], 0)
    return best

def test_D(rng):
    n = 0; nz = 0
    for k, q, dims, m in [(2, 2, 3, 3), (2, 3, 3, 3), (3, 2, 2, 3), (3, 2, 3, 2), (3, 3, 3, 3)]:
        for _ in range(12 if q == 2 else 3):
            T = {}
            for _ in range(rng.randint(2, 5 if q == 3 else 6)):
                T[tuple(rng.randrange(dims) for _ in range(k)) + (rng.randrange(m),)] = rng.randint(-3, 3) or 1
            As = [[[rng.randint(-3, 3) for _ in range(dims)] for _ in range(q)] for _ in range(k)]
            C = [[rng.randint(-3, 3) for _ in range(m)] for _ in range(q)]
            Y = restrict(T, As, C, q, k)
            d1 = Det(Y, q, k); d2 = Det_expansion(T, As, C, q, k)
            assert d1 == d2, (T, As, C)
            if q > mT(T, k): assert d1 == 0
            else: nz += d1 != 0
            n += 1
    U = {(i,) * 4: 1 for i in range(3)}
    I = [[int(i == j) for j in range(3)] for i in range(3)]
    assert Det(restrict(U, [I, I, I], I, 3, 3), 3, 3) == 1
    print("D: Det(Y) = expansion (b) in %d random integer cases (%d with Det != 0); Det = 0 whenever q > m(T); Det(<3>) = 1" % (n, nz))

def in_span(vecs, targets, p):
    """vecs, targets: lists of int lists mod p. True iff every target in span(vecs)."""
    basis = []  # (pivot, vec)
    for v in vecs:
        v = v[:]
        for piv, b in basis:
            if v[piv]:
                c = v[piv]
                v = [(x - c * y) % p for x, y in zip(v, b)]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = pow(v[piv], p - 2, p)
        v = [x * inv % p for x in v]
        basis = [(pv, [(x - b[piv] * y) % p for x, y in zip(b, v)]) for pv, b in basis] + [(piv, v)]
    for t in targets:
        t = t[:]
        for piv, b in basis:
            if t[piv]:
                c = t[piv]
                t = [(x - c * y) % p for x, y in zip(t, b)]
        if any(t): return False
    return True

def has_unit(T, dims, m, q, k, p):
    """Is <q> a restriction of T over F_p? Exhaustive over A_1..A_k; C by linear algebra:
    Y_{j,i} = sum_e C[i,e] Z_e[j], so need the diagonal unit vectors E_i in span{Z_e}."""
    idx = list(product(range(q), repeat=k))
    targets = [[int(js == (i,) * k) for js in idx] for i in range(q)]
    mats = [list(product(product(range(p), repeat=dims[f]), repeat=q)) for f in range(k)]
    count = 0
    for As in product(*mats):
        Z = [[0] * len(idx) for _ in range(m)]
        for key, c in T.items():
            for t, js in enumerate(idx):
                v = c
                for f in range(k):
                    v *= As[f][js[f]][key[f]]
                    if not v: break
                if v: Z[key[k]][t] = (Z[key[k]][t] + v) % p
        count += 1
        if in_span(Z, targets, p): return True, count
    return False, count

def test_A(rng):
    fam = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    for p, reps in [(2, 40), (3, 2)]:
        tot = 0
        for r in range(reps):
            m = 4
            if r == 0:
                T = {a + (e,): 1 for e, a in enumerate(fam)}      # T_H, H intersecting, nu = 1, tau = 2
            else:
                T = {a + (e,): rng.randrange(p) for a in fam for e in range(m)}
                T = {k_: c for k_, c in T.items() if c}
            if not T: continue
            assert mT(T, 3) == 1
            ok, cnt = has_unit(T, (2, 2, 2), m, 2, 3, p)
            assert not ok, T
            tot += cnt
        print("A: F_%d: %d tensors 2x2x2x4 with m(T) = 1 (first one is T_H with flattening ranks 2,2,2,4): no restriction to <2>; %d triples (A_1,A_2,A_3) examined" % (p, reps, tot))
    # sanity of the search: a tensor with m(T) = 2 where <2> is found
    T = {(0, 0, 0, 0): 1, (1, 1, 1, 1): 1}
    assert has_unit(T, (2, 2, 2), 2, 2, 3, 2)[0]
    # control: free factor matters. Z/2 group algebra, all three coordinates constrained (F045)
    G = {(0, 0, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}
    r3 = has_unit(G, (2, 2), 2, 2, 2, 3)[0]; r2 = has_unit(G, (2, 2), 2, 2, 2, 2)[0]
    print("A: control F[Z/2] (order 3, free factor = third): m(T) = %d; Q >= 2 over F_3: %s; over F_2: %s" % (mT(G, 2), r3, r2))
    assert r3 and not r2 and mT(G, 2) == 2

def nu(E):
    best = 0
    for r in range(len(E), 0, -1):
        for S in itertools.combinations(E, r):
            if all(all(x[f] != y[f] for f in range(3)) for x, y in itertools.combinations(S, 2)):
                return r, S
    return 0, ()

def test_B(rng):
    cells = list(product(range(3), repeat=3))
    n = 0; nex = 0
    for _ in range(300):
        E = rng.sample(cells, rng.randint(1, 7))
        q, M = nu(E)
        T = {e + (i,): 1 for i, e in enumerate(E)}
        assert mT(T, 3) == q
        As = [[[int(v == M[j][f]) for v in range(3)] for j in range(q)] for f in range(3)]
        C = [[int(E[e] == M[i]) for e in range(len(E))] for i in range(q)]
        Y = restrict(T, As, C, q, 3)
        assert all(v == int(len(set(key)) == 1) for key, v in Y.items())
        n += 1
        if q == 1 and len(E) >= 3 and nex < 3:
            ok, cnt = has_unit(T, (3, 3, 3), len(E), 2, 3, 2)
            assert not ok
            nex += 1
    print("B: %d random 3-partite hypergraphs on 3+3+3 vertices: m(T_H) = nu(H) and the explicit restriction equals <nu>; %d with nu = 1, |E| >= 3: no <2> over F_2 (all 64^3 triples)" % (n, nex))

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 33)
    test_D(rng); test_A(rng); test_B(rng)
    print("all tests passed")
