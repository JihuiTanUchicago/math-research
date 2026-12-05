"""Auditor tests for proofs/R034_TWO_ROW_EQUALITY_OBSTRUCTION.md and
proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md (LB42).

Exterior algebra over F2 = squarefree commutative algebra; an element is a
frozenset/set of bitmask monomials.  Standard library only.
Modes: pairs, identity, random, lb39, lb42 (default: all).
"""
import sys, random
from itertools import combinations, product
sys.dont_write_bytecode = True

def mul(a, b):
    out = set()
    for i in a:
        for j in b:
            if not i & j:
                out ^= {i | j}
    return out

def add(a, b):
    return set(a) ^ set(b)

def gamma(T, k):
    """k-th divided power: sum of products of k distinct monomials."""
    out = set()
    T = sorted(T)
    def rec(start, left, acc):
        if left == 0:
            out.symmetric_difference_update({acc}); return
        for i in range(start, len(T) - left + 1):
            if not acc & T[i]:
                rec(i + 1, left - 1, acc | T[i])
    rec(0, k, 0)
    return out

def prod(lst):
    r = {0}
    for e in lst:
        r = mul(r, e)
        if not r:
            return r
    return r

def split(F, x):
    """F = pure + x*lin: return (pure, lin)."""
    return {m for m in F if not m & x}, {m ^ x for m in F if m & x}

def rank(vectors):
    """rank over F2 of a list of sets of monomials."""
    idx = {}
    rows = []
    for v in vectors:
        r = 0
        for m in v:
            r |= 1 << idx.setdefault(m, len(idx))
        rows.append(r)
    piv = {}
    rk = 0
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r; rk += 1; break
    return rk

def in_span(v, vectors):
    return rank(list(vectors) + [v]) == rank(list(vectors))

def identity_rhs(dec, x):
    """sum over partitions D,S,U of [p], |D|=|U|, of
    prod_D a_i b_i * prod_U P_i * prod_S (a_i G_i + b_i F_i)."""
    p = len(dec)
    parts = []
    for A, B in dec:
        F, a = split(A, x); G, b = split(B, x)
        parts.append((mul(a, b), mul(F, G), add(mul(a, G), mul(b, F))))
    total = set()
    for lab in product("DSU", repeat=p):
        if lab.count("D") != lab.count("U"):
            continue
        term = prod([parts[i]["DUS".index(lab[i])] for i in range(p)])
        total ^= term
    return total, parts

def check_identity(dec, x, T, name):
    p = len(dec)
    full = set()
    for A, B in dec:
        full ^= mul(A, B)
    assert full == {m | x for m in T}, name + ": not a decomposition of xT"
    rhs, parts = identity_rhs(dec, x)
    lhs = gamma(T, p)
    assert lhs == rhs, name + ": equality identity FAILS"
    # naive expansion (before the LB05 rewriting) as a cross-check
    naive = set()
    for lab in product("DSU", repeat=p):
        if lab.count("D") != lab.count("U"):
            continue
        naive ^= prod([[mul(parts[i][0], parts[i][1]), parts[i][2], {0}]["DSU".index(lab[i])] for i in range(p)])
    assert naive == lhs, name + ": naive expansion fails"
    return len(lhs)

def scramble(dec, rng, steps):
    """random symplectic transvections on the factor list (sum of products unchanged)."""
    dec = [[set(A), set(B)] for A, B in dec]
    p = len(dec)
    for _ in range(steps):
        i, j = rng.randrange(p), rng.randrange(p)
        t = rng.randrange(4)
        if i == j:
            if t % 2: dec[i][0] ^= dec[i][1]
            else: dec[i][1] ^= dec[i][0]
        elif t == 0:   # A_i += A_j, B_j += B_i
            dec[i][0] ^= dec[j][0]; dec[j][1] ^= dec[i][1]
        elif t == 1:   # A_i += B_j, A_j += B_i
            dec[i][0] ^= dec[j][1]; dec[j][0] ^= dec[i][1]
        elif t == 2:   # B_i += A_j, B_j += A_i
            dec[i][1] ^= dec[j][0]; dec[j][1] ^= dec[i][0]
        else:          # B_i += B_j, A_j += A_i
            dec[i][1] ^= dec[j][1]; dec[j][0] ^= dec[i][0]
    return dec

def blocks(p):
    x = 1
    return x, [tuple(1 << (1 + 3 * i + j) for j in range(3)) for i in range(p)]

def pure_data(dec, x):
    """(dimension of pure projected support, rank of projected lift)."""
    pures = []
    for A, B in dec:
        pures += [frozenset(split(A, x)[0]), frozenset(split(B, x)[0])]
    rho = rank(pures)
    # projected lift sum F_i ^ G_i in Lambda^2(Lambda^2 W): rank of the
    # alternating matrix in a basis of the span of the pure factors
    basis = []
    for v in pures:
        if not in_span(v, basis):
            basis.append(v)
    def coords(v):
        # solve v = sum c_k basis_k by brute force (small dimension)
        for bits in product((0, 1), repeat=len(basis)):
            s = set()
            for c, bv in zip(bits, basis):
                if c: s ^= bv
            if s == set(v):
                return bits
        raise AssertionError
    d = len(basis)
    M = [[0] * d for _ in range(d)]
    for k in range(0, len(pures), 2):
        f, g = coords(pures[k]), coords(pures[k + 1])
        for i in range(d):
            for j in range(d):
                M[i][j] ^= (f[i] & g[j]) ^ (f[j] & g[i])
    rows = [sum(M[i][j] << j for j in range(d)) for i in range(d)]
    piv = {}; rk = 0
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv: r ^= piv[h]
            else: piv[h] = r; rk += 1; break
    return rho, rk

def mode_pairs():
    """pair construction of the obstruction note; rho = p+2k, lift rank 4k; identity."""
    rng = random.Random(1)
    for p in (2, 3, 4, 5):
        x, bl = blocks(p)
        T = {e | f | g for e, f, g in bl}
        for k in range(p // 2 + 1):
            dec = []
            for q in range(k):
                (e, f, g), (h, i, j) = bl[2 * q], bl[2 * q + 1]
                dec.append(({f | g, x | h}, {i | j, x | e}))
                dec.append(({f | i}, {g | j}))
            for (e, f, g) in bl[2 * k:]:
                dec.append(({x | e}, {f | g}))
            assert len(dec) == p
            rho, rk = pure_data(dec, x)
            assert (rho, rk) == (p + 2 * k, 4 * k), (p, k, rho, rk)
            n = check_identity(dec, x, T, "pairs")
            for trial in range(6):
                d2 = scramble(dec, rng, 12)
                check_identity(d2, x, T, "pairs scrambled")
                assert pure_data(d2, x) == (rho, rk)
            print(f"pairs p={p} k={k}: rho={rho} lift rank={rk} identity OK (gamma_p has {n} monomial), 6 scrambles OK")

def mode_identity():
    """LB40 local types and LB42 shears, scrambled; the identity on each."""
    rng = random.Random(2)
    cnt = 0
    for p in (2, 3, 4):
        x, bl = blocks(p)
        T = {e | f | g for e, f, g in bl}
        for types in product((0, 1), repeat=p):
            dec = []
            for t, (u, v, w) in zip(types, bl):
                dec.append(({x | u}, {v | w}) if t == 0 else ({u | v, x | v}, {u | w}))
            rho, rk = pure_data(dec, x)
            assert (rho, rk) == (p + sum(types), 2 * sum(types))
            check_identity(dec, x, T, "LB40 types")
            for trial in range(4):
                d2 = scramble(dec, rng, 15)
                check_identity(d2, x, T, "LB40 scrambled")
                assert pure_data(d2, x) == (rho, rk)
                cnt += 1
    print(f"identity: all LB40 type choices p=2,3,4 and {cnt} scrambled lifts OK; rho=p+j, projected rank 2j = 2rho-2p")

def mode_lb39():
    """slice x1 = 0 of the LB39 certificate: rho = 2p, projected lift rank 2p, pure products zero."""
    for p in (3, 5, 7, 9):
        h = (p + 1) // 2
        x = 1
        y = [1 << (1 + b) for b in range(p)]
        z = [1 << (1 + p + b) for b in range(p)]
        w = [1 << (1 + 2 * p + b) for b in range(p)]
        T = {y[b] | z[b] | w[2 * b % p] for b in range(p)}
        dec = [({y[b] | w[2 * b % p], x | z[(b + h) % p]},
                {w[2 * b % p] | z[(b + h) % p], x | z[b]}) for b in range(p)]
        full = set()
        for A, B in dec:
            full ^= mul(A, B)
            assert not mul(split(A, x)[0], split(B, x)[0])
        assert full == {m | x for m in T}
        rho, rk = pure_data(dec, x) if p <= 7 else (rank([frozenset(split(F, x)[0]) for AB in dec for F in AB]), None)
        assert rho == 2 * p and rk in (2 * p, None)
        if p <= 5:
            check_identity(dec, x, T, "LB39 slice")
        print(f"lb39 slice p={p}: decomposition of x0*T0 OK, pure products all zero, rho={rho}, projected lift rank={rk}")

def mode_lb42():
    """both shear families, every ell, EVERY choice of local types in the other blocks."""
    for p in (2, 3, 4):
        x, bl = blocks(p)
        T = {a | b | c for a, b, c in bl}
        u, v, w = bl[0]
        off = [a for b in bl[1:] for a in b]
        W = [a for b in bl for a in b]
        stats = {}
        for twisted in (0, 1):
            for types in product((0, 1), repeat=p - 1):
                for bits in product((0, 1), repeat=len(off)):
                    ell = {zv for bit, zv in zip(bits, off) if bit}
                    if not twisted:
                        first = ({x | u}, add({v | w}, mul({u}, ell)))
                        proj = {v | w}
                    else:
                        first = ({u | v, x | v}, add({u | w}, mul({v}, ell)))
                        proj = {u | w}
                    dec = [first]
                    for t, (a, b, c) in zip(types, bl[1:]):
                        dec.append(({x | a}, {b | c}) if t == 0 else ({a | b, x | b}, {a | c}))
                    full = set()
                    for A, B in dec:
                        full ^= mul(A, B)
                    assert full == {m | x for m in T}
                    pures = [frozenset(split(F, x)[0]) for AB in dec for F in AB]
                    rho = rank(pures)
                    j = twisted + sum(types)
                    assert rho == p + j
                    gens = [g for g in pures if g]
                    # all coordinate projections pi_i applied to all generators
                    preserved = True
                    for (a, b, c) in bl:
                        mask = a | b | c
                        for g in gens:
                            pg = {m for m in g if m & mask == m}
                            if not in_span(pg, gens):
                                preserved = False
                    assert in_span(proj, gens) == (not ell)
                    assert preserved == (not ell)
                    key = (twisted, rho)
                    s = stats.setdefault(key, [0, 0])
                    s[0] += 1; s[1] += bool(ell)
        rhos = sorted({r for (_, r), s in stats.items() if s[1]})
        print(f"lb42 p={p}: " + ", ".join(f"family{t+1} rho={r}: {s[0]} lifts, {s[1]} not block-preserving"
              for (t, r), s in sorted(stats.items())))
        assert rhos == list(range(p, 2 * p + 1))
        print(f"   nonlocal lifts occur at every rho in {rhos[0]}..{rhos[-1]}")

def mode_random():
    """identity on decompositions with generic T: pure parts duplicated, then scrambled."""
    rng = random.Random(3)
    x = 1
    nonzero = 0
    for trial in range(60):
        n = rng.choice((7, 8, 9))
        V = [1 << (1 + i) for i in range(n)]
        quad = [a | b for a, b in combinations(V, 2)]
        m = rng.choice((1, 2))
        dec = []
        for _ in range(m):
            F = set(rng.sample(quad, rng.randint(1, 3))); G = set(rng.sample(quad, rng.randint(1, 3)))
            for _ in range(2):
                a = set(rng.sample(V, rng.randint(0, 2))); b = set(rng.sample(V, rng.randint(0, 2)))
                dec.append((F ^ {x | v for v in a}, G ^ {x | v for v in b}))
        dec = scramble(dec, rng, 10)
        full = set()
        for A, B in dec:
            full ^= mul(A, B)
        assert all(mm & x for mm in full)
        T = {mm ^ x for mm in full}
        nonzero += bool(check_identity(dec, x, T, "random"))
    print(f"random: identity OK on 60 decompositions with 2 or 4 products; gamma_p(T) nonzero in {nonzero}")

if __name__ == "__main__":
    modes = sys.argv[1:] or ["pairs", "identity", "random", "lb39", "lb42"]
    for m in modes:
        globals()["mode_" + m]()
