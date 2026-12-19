#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 305) of proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md (LB42).

Question of this pass: the file says "permuting blocks or changing bases inside blocks preserves the
obstruction". Are these ALL linear automorphisms of T = sum_i u_i v_i w_i ?  (If T had other automorphisms, the
block structure would not be canonical and the counterexample could depend on the choice of blocks.)
  contraction: for every nonzero functional phi on W, rank(phi contracted into T) = 2 * #{blocks where phi != 0}
               (p = 2, 3, 4, exhaustive). So the block decomposition of W* is determined by T.
  stabilizer:  backtracking count of {g in GL_6(F2) : T(ga, gb, gc) = T(a, b, c)} for p = 2;
               predicted |GL_3(F2)|^2 * 2 = 56448, every element mapping blocks to blocks.
  height:      gamma_2 != 0 and gamma_3 = 0 for the two-row form at p = 7, lambda = 3 (sentence "height is two").
Standard library only.
"""
import itertools, sys

def det3(a, b, c):   # a, b, c: 3-bit vectors
    d = 0
    for s in itertools.permutations(range(3)):
        d ^= (a >> s[0] & 1) & (b >> s[1] & 1) & (c >> s[2] & 1)
    return d

def Tval(p):
    D = [[[det3(a, b, c) for c in range(8)] for b in range(8)] for a in range(8)]
    def T(a, b, c):
        v = 0
        for i in range(p):
            v ^= D[a >> 3*i & 7][b >> 3*i & 7][c >> 3*i & 7]
        return v
    return T

def contraction():
    for p in (2, 3, 4):
        n = 3*p; T = Tval(p); ok = True; hist = {}
        E = [1 << i for i in range(n)]
        for phi in range(1, 1 << n):
            # phi as a vector via the standard pairing: (phi contracted into T)(b, c) = sum_a phi_a T(e_a, b, c)
            rows = []
            for b in range(n):
                r = 0
                for c in range(n):
                    v = 0
                    for a in range(n):
                        if phi >> a & 1: v ^= T(E[a], E[b], E[c])
                    r |= v << c
                rows.append(r)
            basis = []
            for r in rows:
                for x in basis: r = min(r, r ^ x)
                if r: basis.append(r)
            hit = sum(1 for i in range(p) if phi >> 3*i & 7)
            hist[hit] = hist.get(hit, 0) + 1
            if len(basis) != 2*hit: ok = False
        print("contraction p=%d: rank = 2 * (blocks hit) for all %d functionals: %s ; functionals by blocks hit: %s"
              % (p, (1 << n) - 1, ok, dict(sorted(hist.items()))))

def stabilizer():
    p = 2; n = 6; T = Tval(p)
    tab = [[[T(a, b, c) for c in range(64)] for b in range(64)] for a in range(64)]
    E = [1 << i for i in range(n)]
    target = {}
    for tr in itertools.combinations(range(n), 3):
        target[tr] = T(E[tr[0]], E[tr[1]], E[tr[2]])
    count = 0; blockpres = 0; nodes = 0
    img = []
    def span_contains(vs, x):
        basis = []
        for r in vs:
            for b in basis: r = min(r, r ^ b)
            if r: basis.append(r)
        for b in basis: x = min(x, x ^ b)
        return x == 0
    def rec(k):
        nonlocal count, blockpres, nodes
        if k == n:
            count += 1
            b0 = [v for v in img[:3]]; 
            first = all(v < 8 for v in img[:3]) and all(v & 7 == 0 for v in img[3:])
            swap = all(v & 7 == 0 for v in img[:3]) and all(v < 8 for v in img[3:])
            blockpres += first or swap
            return
        for v in range(1, 64):
            if span_contains(img, v): continue
            good = True
            for i in range(k):
                for j in range(i + 1, k):
                    if tab[img[i]][img[j]][v] != target[(i, j, k)]: good = False; break
                if not good: break
            if good:
                nodes += 1
                img.append(v); rec(k + 1); img.pop()
    rec(0)
    print("stabilizer p=2: |Stab_GL6(T)| = %d (predicted 168^2 * 2 = %d); block-preserving or block-swapping: %d; search nodes %d"
          % (count, 168*168*2, blockpres, nodes))

def height():
    p, lam = 7, 3
    X = lambda i: 1 << i
    Y = lambda i: 1 << (2 + i % p); Z = lambda i: 1 << (2 + p + i % p); Wv = lambda i: 1 << (2 + 2*p + i % p)
    Q = [X(a) | Y(b) | Z(a + b) | Wv(a + lam*b) for a in (0, 1) for b in range(p)]
    def gamma(k):
        E = [set() for _ in range(k + 1)]; E[0] = {0}
        for m in Q:
            for j in range(k, 0, -1):
                E[j] ^= {m | e for e in E[j-1] if not m & e}
        return E[k]
    print("height p=7 lam=3 two-row form on 23 variables: gamma_2 has %d monomials, gamma_3 has %d" % (len(gamma(2)), len(gamma(3))))

if __name__ == "__main__":
    for mode in sys.argv[1:]:
        {"contraction": contraction, "stabilizer": stabilizer, "height": height}[mode]()
