#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 300): proofs/TERM_RANK_F2_CLAUDE.md (R226, R227). Standard library only.
Modes:
  sym     the characteristic-2 Cauchy-Binet identity as an identity of POLYNOMIALS with coefficients
          in F_2 (entries of the maps and of the tensor are independent indeterminates), so it holds
          over every commutative ring of characteristic 2. Polynomials = sets of monomials (sorted
          tuples of variable ids), addition = symmetric difference.
  planted SEED N   R226 on planted sparse tensors over F_2: <q> on [q]^3 plus random cells having an
          index outside [q] (Q >= q by coordinate projection), scrambled by random elementary
          operations in the three legs (Q unchanged); nu(supp) >= q is asserted by exact search.
"""
import sys, itertools, random, time
from itertools import permutations, combinations, product

def padd(P, Q):
    return P ^ Q
def pmul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            R ^= {tuple(sorted(a + b))}
    return R

def Pd(S, q, d):
    """S: dict index tuple -> polynomial; P_d = sum over (sigma_2..sigma_d) prod_i S[i, sigma_2(i), ...]."""
    tot = set()
    perms = list(permutations(range(q)))
    for sig in product(perms, repeat=d - 1):
        term = {()}
        for i in range(q):
            term = pmul(term, S[(i,) + tuple(s[i] for s in sig)])
            if not term:
                break
        tot ^= term
    return tot

def per(M, q):
    tot = set()
    for s in permutations(range(q)):
        term = {()}
        for i in range(q):
            term = pmul(term, M[i][s[i]])
        tot ^= term
    return tot

def sym_case(q, dims, factors):
    """T generic of format dims; maps (q x dims[f]) generic in the legs listed in `factors`, identity
    elsewhere (then dims[f] must be q)."""
    d = len(dims); vid = [0]
    def var():
        vid[0] += 1
        return {(vid[0],)}
    T = {idx: var() for idx in product(*[range(n) for n in dims])}
    maps = {}
    for f in range(d):
        if f in factors:
            maps[f] = [[var() for _ in range(dims[f])] for _ in range(q)]
        else:
            assert dims[f] == q
    # left side: image tensor
    img = {}
    for out in product(range(q), repeat=d):
        tot = set()
        for idx in product(*[range(n) for n in dims]):
            term = T[idx]
            for f in range(d):
                if f in factors:
                    term = pmul(term, maps[f][out[f]][idx[f]])
                elif idx[f] != out[f]:
                    term = set()
                if not term:
                    break
            tot ^= term
        img[out] = tot
    lhs = Pd(img, q, d)
    # right side
    rhs = set()
    choices = [list(combinations(range(dims[f]), q)) if f in factors else [tuple(range(q))] for f in range(d)]
    for Js in product(*choices):
        coef = {()}
        for f in range(d):
            if f in factors:
                coef = pmul(coef, per([[maps[f][i][j] for j in Js[f]] for i in range(q)], q))
        sub = {idx: T[tuple(Js[f][idx[f]] for f in range(d))] for idx in product(range(q), repeat=d)}
        rhs ^= pmul(coef, Pd(sub, q, d))
    assert lhs == rhs, ("identity fails", q, dims, factors)
    print("sym: q = %d format %s maps in legs %s: polynomial identity holds (%d monomials)"
          % (q, "x".join(map(str, dims)), sorted(factors), len(lhs)), flush=True)

def mode_sym():
    t0 = time.time()
    sym_case(2, (3, 3, 3), {0, 1, 2})
    sym_case(2, (4, 2, 2), {0}); sym_case(2, (2, 4, 2), {1}); sym_case(2, (2, 2, 4), {2})
    sym_case(3, (4, 3, 3), {0}); sym_case(3, (3, 4, 3), {1}); sym_case(3, (3, 3, 4), {2})
    sym_case(3, (5, 3, 3), {0})
    sym_case(2, (3, 2, 2, 2), {0}); sym_case(2, (2, 2, 3, 2), {2}); sym_case(2, (3, 3, 2, 2), {0, 1})
    sym_case(2, (2, 2, 2, 2, 3), {4})
    sym_case(4, (5, 4, 4), {0}); sym_case(4, (4, 5, 4), {1}); sym_case(4, (4, 4, 5), {2})
    sym_case(3, (4, 4, 3), {0, 1}); sym_case(3, (4, 4, 4), {0, 1, 2})
    print("sym: done in %.1f s" % (time.time() - t0))

def has_matching(cells, q):
    cells = sorted(cells)
    def rec(start, used, k):
        if k == q:
            return True
        for i in range(start, len(cells)):
            c = cells[i]
            if c[0] in used[0] or c[1] in used[1] or c[2] in used[2]:
                continue
            for f in range(3):
                used[f].add(c[f])
            ok = rec(i + 1, used, k + 1)
            for f in range(3):
                used[f].discard(c[f])
            if ok:
                return True
        return False
    return rec(0, [set(), set(), set()], 0)

def mode_planted(seed, N):
    rnd = random.Random(seed); stats = {}
    for (q, n) in ((2, 3), (3, 4), (3, 5), (4, 5), (4, 6), (5, 6)):
        mn = None; sizes = 0
        for _ in range(N):
            cells = {(i, i, i) for i in range(q)}
            for _ in range(rnd.randrange(0, 2 * n)):
                c = tuple(rnd.randrange(n) for _ in range(3))
                if max(c) >= q:
                    cells ^= {c}
            for _ in range(rnd.randrange(0, 7)):       # elementary operations: row a += row b in leg f
                f = rnd.randrange(3); a, b = rnd.sample(range(n), 2)
                add = set()
                for c in cells:
                    if c[f] == b:
                        d = list(c); d[f] = a; add ^= {tuple(d)}
                cells ^= add
            assert has_matching(cells, q), ("R226 violated", q, n, sorted(cells))
            k = q
            while has_matching(cells, k + 1):
                k += 1
            mn = k - q if mn is None else min(mn, k - q); sizes += len(cells)
        print("planted: q = %d box %d^3 instances %d, mean support %.1f cells, nu >= q in all; smallest nu - q seen %d"
              % (q, n, N, sizes / N, mn), flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "sym":
        mode_sym()
    else:
        mode_planted(int(sys.argv[2]), int(sys.argv[3]))
