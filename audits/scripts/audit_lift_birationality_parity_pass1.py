#!/usr/bin/env python3
"""Audit script (run 234) for
proofs/HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md
(ChatGPT round 64).  Python 3 standard library only.

Exterior algebra over F2 = squarefree commutative algebra; a form is a set of
bitmask monomials.

T1  Lemma A: the double-contraction identity for random A_i, B_i and random
    covectors x, y (general form, without assuming mu(H) = 0).
T2  Lemma B(ii) at the reference point T0 with SMALL blocks (t = 1, 2; block
    size s = 2, 4, 6, 8): is mu injective on the tangent space U ^ E ?
    (criterion: rank of (v_1..v_2t) -> sum A_i v_i equals 2t e - t(2t+1)).
T3  Lemma F (n = 4, t = 1, 2; n = 5, t = 1) and the n = 4 lift count
    (651 = 315 + 336).
T4  Theorem E: the homogeneous recurrence for the formal inverse, on a toy map
    with an invertible linear part and a truncated geometric series.
T5  Round 63 Section 6 gadget as used in Theorem G: constraint system ->
    labeled exact cover -> simple 3-uniform hypergraph; number of perfect
    matchings = number of satisfying assignments (random small systems).
T6  Theorem G formula over F4 (m = 2, 3, random H) and the interpolation
    pipeline of Theorem H run on ghat over F32 (m = 2), Theorem I bit
    extraction over F4.
Usage: python3 audit_lift_birationality_parity_pass1.py [seed]
"""
import sys, random, itertools

def mul(A, B):
    R = set()
    for m in A:
        for k in B:
            if not m & k:
                R ^= {m | k}
    return R

def add(A, B):
    return set(A) ^ set(B)

def rank_ints(vs):
    piv = {}
    for v in vs:
        while v:
            p = v.bit_length() - 1
            if p in piv:
                v ^= piv[p]
            else:
                piv[p] = v
                break
    return len(piv)

def contract(x, F, n):
    """contraction by the covector x (bitmask of coordinates) of a form F."""
    R = set()
    for m in F:
        for a in range(n):
            if x >> a & 1 and m >> a & 1:
                R ^= {m ^ (1 << a)}
    return R

def randquad(n, rng):
    return {(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n) if rng.random() < 0.5}

def T1(rng):
    cnt = 0
    for n in (4, 5, 6, 7):
        for _ in range(60):
            r = rng.randint(1, 3)
            AB = [(randquad(n, rng), randquad(n, rng)) for _ in range(r)]
            Q = set()
            for A, B in AB:
                Q ^= mul(A, B)
            x, y = rng.randrange(1, 1 << n), rng.randrange(1, 1 << n)
            lhs = contract(y, contract(x, Q, n), n)
            rhs = set()
            for A, B in AB:
                axy = contract(y, contract(x, A, n), n)   # {0} or empty
                bxy = contract(y, contract(x, B, n), n)
                if axy: rhs ^= B
                if bxy: rhs ^= A
                rhs ^= mul(contract(x, A, n), contract(y, B, n))
                rhs ^= mul(contract(y, A, n), contract(x, B, n))
            assert lhs == rhs
            cnt += 1
    print("T1 double-contraction identity: %d random cases OK" % cnt)

def T2():
    for t in (1, 2):
        for s in (2, 4, 6, 8):
            if t == 2 and s == 8:
                continue
            n = 2 * t * s
            quads = [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]
            e = len(quads)
            A = []
            for i in range(2 * t):
                A.append({(1 << (i * s + 2 * j)) | (1 << (i * s + 2 * j + 1)) for j in range(s // 2)})
            idx = {}
            cols = []
            for i in range(2 * t):
                for q in quads:
                    v = 0
                    for m in A[i]:
                        if not m & q:
                            k = m | q
                            if k not in idx:
                                idx[k] = len(idx)
                            v ^= 1 << idx[k]
                    cols.append(v)
            rk = rank_ints(cols)
            r0 = 2 * t
            need = r0 * e - r0 * (r0 + 1) // 2
            d = r0 * (r0 - 1) // 2 + r0 * (e - r0)
            print("T2 t=%d block=%d n=%d e=%d d=%d: rank of mu on U^E = %d (injective iff %d): %s"
                  % (t, s, n, e, d, rk - 0, need, "INJECTIVE" if rk == need else "not injective"))

def T3():
    # n = 4
    n = 4
    quads = [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]
    E = []
    for c in range(64):
        E.append(frozenset(quads[i] for i in range(6) if c >> i & 1))
    top = 15
    prod = [[(top in mul(E[a], E[b])) for b in range(64)] for a in range(64)]
    N1 = [0, 0]
    for a in range(64):
        for b in range(64):
            N1[prod[a][b]] += 1
    N2 = [N1[0] * N1[0] + N1[1] * N1[1], 2 * N1[0] * N1[1]]
    print("T3 n=4: ordered pairs with AB=0 / AB=Q:", N1, " t=2 counts:", N2,
          " all even:", all(v % 2 == 0 for v in N1 + N2))
    assert all(v % 2 == 0 for v in N1 + N2)
    part = [sum(1 for b in range(64) if prod[a][b]) for a in range(1, 64)]
    assert set(part) == {32}
    spaces = {}
    for a in range(1, 64):
        for b in range(1, 64):
            if a != b:
                spaces[frozenset((a, b, a ^ b))] = prod[a][b]
    vals = list(spaces.values())
    print("T3 n=4: distinct rank-two bivectors %d, with image 0: %d, with image Q: %d"
          % (len(vals), vals.count(False), vals.count(True)))
    assert (len(vals), vals.count(False), vals.count(True)) == (651, 315, 336)
    # the three ordered-basis products agree on each 2-space (well defined)
    for sp in list(spaces)[:200]:
        a, b, c = sorted(sp)
        assert prod[a][b] == prod[a][c] == prod[b][c]
    # n = 5, t = 1: counts for every Q in Lambda^4 (dim 5)
    n = 5
    quads = [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]
    quarts = [31 ^ (1 << a) for a in range(n)]
    def vec(F):
        return sum(1 << i for i, m in enumerate(quarts) if m in F)
    table = [[vec(mul({p}, {q})) for q in quads] for p in quads]
    cnt = [0] * 32
    for a in range(1024):
        img = [0] * 10
        for i in range(10):
            if a >> i & 1:
                for j in range(10):
                    img[j] ^= table[i][j]
        cur = 0
        cnt[0] += 1
        for g in range(1, 1024):
            low = (g & -g).bit_length() - 1
            cur ^= img[low]
            cnt[cur] += 1
    print("T3 n=5 t=1: counts per Q all even:", all(c % 2 == 0 for c in cnt), " distinct values:", sorted(set(cnt)))
    assert all(c % 2 == 0 for c in cnt)

# ---- T4: polynomials over F2 in d variables: set of exponent tuples
def pmul(P, Q, k):
    R = set()
    for a in P:
        da = sum(a)
        for b in Q:
            if da + sum(b) <= k:
                R ^= {tuple(x + y for x, y in zip(a, b))}
    return R

def pcompose(P, subs, k, d):
    """P(subs[0], ..., subs[d-1]) truncated at total degree k."""
    one = {tuple([0] * d)}
    R = set()
    cache = {}
    for mon in P:
        term = one
        for i, ex in enumerate(mon):
            for _ in range(ex):
                term = pmul(term, subs[i], k)
        R ^= term
    return R

def T4(rng):
    d, k = 3, 5
    var = [{tuple(1 if j == i else 0 for j in range(d))} for i in range(d)]
    ok = 0
    for trial in range(8):
        while True:
            J = [[rng.randint(0, 1) for _ in range(d)] for _ in range(d)]
            if rank_ints([sum(J[i][j] << j for j in range(d)) for i in range(d)]) == d:
                break
        # inverse of J over F2 by brute force
        import itertools as it
        Jinv = None
        for cand in it.product((0, 1), repeat=d * d):
            M = [cand[i * d:(i + 1) * d] for i in range(d)]
            if all(sum(M[i][l] * J[l][j] for l in range(d)) % 2 == (i == j) for i in range(d) for j in range(d)):
                Jinv = M
                break
        mons = [m for m in it.product(range(k + 1), repeat=d) if 2 <= sum(m) <= 3]
        F = []
        for i in range(d):
            P = set()
            for j in range(d):
                if J[i][j]:
                    P ^= var[j]
            P ^= {m for m in mons if rng.random() < 0.3}
            # truncated geometric series piece u1 u2 (u3 + u3^2 + ... ), as for P^(-1)
            P ^= {(1, 1, j) for j in range(1, k - 1)}
            F.append(P)
        def comp(P, j):
            return {m for m in P if sum(m) == j}
        u = [set() for _ in range(d)]          # sum of u_1..u_{j-1}
        y = var
        for i in range(d):
            for l in range(d):
                if Jinv[i][l]:
                    u[i] ^= y[l]
        for j in range(2, k + 1):
            Fj = [comp(pcompose(F[i], u, j, d), j) for i in range(d)]
            new = [set() for _ in range(d)]
            for i in range(d):
                for l in range(d):
                    if Jinv[i][l]:
                        new[i] ^= Fj[l]
            for i in range(d):
                u[i] ^= new[i]
        for i in range(d):
            assert pcompose(F[i], u, k, d) == var[i]
        ok += 1
    print("T4 formal inverse recurrence: F(G(y)) = y through degree %d on %d toy maps OK" % (k, ok))

# ---- T5: exact cover gadget of round 63 Section 6
def count_pm(nv, triples):
    by = [[] for _ in range(nv)]
    for i, tr in enumerate(triples):
        for v in tr:
            by[v].append(i)
    covered = [False] * nv
    def rec(left):
        if left == 0:
            return 1
        best, bo = None, None
        for v in range(nv):
            if not covered[v]:
                opts = [i for i in by[v] if not any(covered[w] for w in triples[i])]
                if best is None or len(opts) < len(bo):
                    best, bo = v, opts
                    if len(opts) <= 1:
                        break
        tot = 0
        for i in bo:
            for w in triples[i]:
                covered[w] = True
            tot += rec(left - 3)
            for w in triples[i]:
                covered[w] = False
        return tot
    return rec(nv)

def gadget(nvars, constraints):
    """constraints: list of (tuple of distinct variables, set of satisfying local tuples)."""
    names = {}
    def el(x):
        if x not in names:
            names[x] = len(names)
        return names[x]
    sets = []
    for i in range(nvars):
        for b in (0, 1):
            sets.append([el(('v', i))] + [el(('u', i, c, b)) for c, (vs, _) in enumerate(constraints) if i in vs])
    for c, (vs, sat) in enumerate(constraints):
        for beta in sat:
            sets.append([el(('w', c))] + [el(('u', i, c, 1 - bi)) for i, bi in zip(vs, beta)])
    U = len(names)
    nv = 3 * U
    triples = []
    for S in sets:
        bd = [3 * x + c for x in S for c in range(3)]
        l = len(bd)
        a = list(range(nv, nv + l)); b = list(range(nv + l, nv + 2 * l)); c = list(range(nv + 2 * l, nv + 3 * l))
        nv += 3 * l
        for j in range(l):
            triples.append((bd[j], a[j], b[j]))
            triples.append((a[j], b[(j + 1) % l], c[j]))
        for k in range(l // 3):
            triples.append((c[3 * k], c[3 * k + 1], c[3 * k + 2]))
    assert len(set(map(frozenset, triples))) == len(triples) and nv % 3 == 0
    return nv, triples

def T5(rng):
    done = 0
    seen = set()
    for trial in range(14):
        nvars = rng.randint(2, 4)
        cons = []
        for _ in range(rng.randint(1, 3)):
            ar = rng.randint(1, min(3, nvars))
            vs = tuple(rng.sample(range(nvars), ar))
            sat = {b for b in itertools.product((0, 1), repeat=ar) if rng.random() < 0.6}
            cons.append((vs, sat))
        nsat = sum(1 for x in itertools.product((0, 1), repeat=nvars)
                   if all(tuple(x[i] for i in vs) in sat for vs, sat in cons))
        nv, triples = gadget(nvars, cons)
        npm = count_pm(nv, triples)
        assert npm == nsat, (nvars, cons, nsat, npm)
        seen.add(nsat)
        done += 1
    print("T5 gadget: %d random constraint systems, #perfect matchings = #satisfying assignments (values seen %s) OK"
          % (done, sorted(seen)))

# ---- T6: F4 and F32
def gf_mul(a, b, mod, k):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> k & 1:
            a ^= mod
    return r

def gf_inv(a, mod, k):
    r = 1
    for _ in range((1 << k) - 2):
        r = gf_mul(r, a, mod, k)
    return r

def perfect_matchings(m):
    V = list(range(3 * m))
    out = []
    def rec(rem, cur):
        if not rem:
            out.append(tuple(cur)); return
        v = rem[0]
        for a, b in itertools.combinations(rem[1:], 2):
            rec([w for w in rem if w not in (v, a, b)], cur + [(v, a, b)])
    rec(V, [])
    return out

def ghat(z, triples, pms, mod, k):
    tot = 0
    for pm in pms:
        s = set(pm)
        w = 1
        for tr in triples:
            w = gf_mul(w, z[tr] if tr in s else 1 ^ z[tr], mod, k)
            if not w:
                break
        tot ^= w
    return tot

def T6(rng):
    F4 = (0b111, 2)
    alpha = 2
    for x in range(4):
        b = x ^ gf_mul(x, x, *F4)
        a = x ^ gf_mul(alpha, b, *F4)
        assert b in (0, 1) and a in (0, 1) and x == a ^ gf_mul(alpha, b, *F4)
    print("T6 Theorem I bit extraction b = x + x^2, a = x + alpha b on F4 OK")
    for m, trials in ((2, 300), (3, 40)):
        triples = list(itertools.combinations(range(3 * m), 3))
        pms = perfect_matchings(m)
        par = [0, 0]
        for _ in range(trials):
            H = {tr for tr in triples if rng.random() < 0.5}
            z = {tr: (alpha if tr in H else 0) for tr in triples}
            val = ghat(z, triples, pms, *F4)
            npm = sum(1 for pm in pms if all(tr in H for tr in pm))
            w = 1
            for _i in range(m):
                w = gf_mul(w, alpha, *F4)
            for _i in range(len(H) - m):
                w = gf_mul(w, 1 ^ alpha, *F4)
            if len(H) >= m:
                assert w != 0 and val == (w if npm % 2 else 0)
            else:
                assert val == 0
            par[npm % 2] += 1
        print("T6 Theorem G formula, m=%d (M=%d, %d perfect matchings): %d random H OK (parities %s)"
              % (m, len(triples), len(pms), trials, par))
    # Theorem H pipeline on ghat, m = 2, field F32 (x^5 + x^2 + 1), M = 20
    F32 = (0b100101, 5)
    m = 2
    triples = list(itertools.combinations(range(6), 3))
    pms = perfect_matchings(m)
    M = len(triples)
    pts = list(range(M + 1))
    par = [0, 0]
    for _ in range(40):
        H = {tr for tr in triples if rng.random() < 0.5}
        vals = [ghat({tr: (x if tr in H else 0) for tr in triples}, triples, pms, *F32) for x in pts]
        # Lagrange interpolation: coefficients of the polynomial of degree <= M
        coef = [0] * (M + 1)
        for i, xi in enumerate(pts):
            num = [1]
            den = 1
            for j, xj in enumerate(pts):
                if j != i:
                    new = [0] * (len(num) + 1)
                    for dgr, c in enumerate(num):
                        new[dgr + 1] ^= c
                        new[dgr] ^= gf_mul(c, xj, *F32)
                    num = new
                    den = gf_mul(den, xi ^ xj, *F32)
            sc = gf_mul(vals[i], gf_inv(den, *F32), *F32)
            for dgr, c in enumerate(num):
                coef[dgr] ^= gf_mul(c, sc, *F32)
        npm = sum(1 for pm in pms if all(tr in H for tr in pm))
        assert coef[0] == 0 and coef[1] == 0 and coef[m] == npm % 2, (coef, npm)
        par[npm % 2] += 1
    print("T6 Theorem H pipeline on ghat over F32 (M+1 = %d points): degree-m coefficient = parity, 40 random H OK (parities %s)" % (M + 1, par))

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 234
    rng = random.Random(seed)
    T1(rng); T2(); T3(); T4(rng); T5(rng); T6(rng)
    print("ALL DONE seed", seed)
