#!/usr/bin/env python3
"""Second AI audit, checklist item 23 (run 11, 2026-12-04).
Independent checks for proofs/GRAPH_STRENGTH_MOD_IDEAL.md, R009_DEFINITION.md,
Q3_STRENGTH_STATUS.md, Q3_CASE_54.md.  Standard library only.
Exterior algebra over F2 = squarefree commutative algebra; an element is a
Python set of bitmask monomials.  Run: python3 audit_item23.py  (about 1 min)
"""
import itertools, sys, time
from fractions import Fraction
from math import comb

def mul(P, R):
    out = set()
    for a in P:
        for b in R:
            if a & b == 0:
                out ^= {a | b}
    return out

def gamma(P, j):
    """j-th divided power: sum over j-subsets of monomials of their product."""
    out = set()
    for S in itertools.combinations(sorted(P), j):
        m = 0; ok = True
        for a in S:
            if m & a: ok = False; break
            m |= a
        if ok: out ^= {m}
    return out

def rank_f2(rows):
    basis = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; r += 1; break
    return r

# ---------------------------------------------------------------- graphs
def graph_data(N, edges):
    x = [1 << i for i in range(N)]; y = [1 << (N + i) for i in range(N)]
    p = [x[i] | y[i] for i in range(N)]
    em = [x[a] | x[b] for a, b in edges]
    inI = lambda m: any(m & e == e for e in em)
    Q = {p[i] | p[j] for i, j in itertools.combinations(range(N), 2)}
    return x, y, p, inI, Q

def alpha(N, edges):
    E = set(map(frozenset, edges))
    for k in range(N, 0, -1):
        for S in itertools.combinations(range(N), k):
            if all(frozenset(q) not in E for q in itertools.combinations(S, 2)):
                return k
    return 0

def mr(N, edges):
    E = sorted(set(tuple(sorted(e)) for e in edges))
    best = None
    for bits in range(1 << len(E)):
        M = [[0] * N for _ in range(N)]
        for i, j in itertools.combinations(range(N), 2):
            M[i][j] = M[j][i] = 1
        for k, (i, j) in enumerate(E):
            M[i][j] = M[j][i] = bits >> k & 1
        r = rank_f2([sum(M[i][j] << j for j in range(N)) for i in range(N)])
        if best is None or r < best: best = r
    return best

def complement_3colourable(N, edges):
    E = set(tuple(sorted(e)) for e in edges)
    non = [q for q in itertools.combinations(range(N), 2) if q not in E]
    return any(all(c[i] != c[j] for i, j in non) for c in itertools.product(range(3), repeat=N))

def sigma_mod_le1(N, edges, verbose="", maxd=15):
    """Decide whether Q_G = R R' modulo I.  R runs over the annihilator of Q_G
    in degree 2 of the quotient (necessary since R R = 0); R' is ARBITRARY in
    degree 2 of the quotient (the author's r324b.py restricts R' as well)."""
    x, y, p, inI, Q = graph_data(N, edges)
    red = lambda S: {m for m in S if not inI(m)}
    Qr = red(Q)
    q2 = [m for m in ((1 << a) | (1 << b) for a, b in itertools.combinations(range(2 * N), 2)) if not inI(m)]
    # annihilator
    idx6 = {}
    cols = []
    for q in q2:
        v = 0
        for m in red(mul(Qr, {q})): v |= 1 << idx6.setdefault(m, len(idx6))
        cols.append(v)
    basis = {}; null = []
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h][0]; c ^= basis[h][1]
            else: basis[h] = (v, c); break
        else: null.append(c)
    d = len(null)
    if d > maxd:
        if verbose: print("  %-28s dim Ann %d > %d: search skipped" % (verbose, d, maxd), flush=True)
        return None, d
    Rk = [{q2[k] for k in range(len(q2)) if c >> k & 1} for c in null]
    idx4 = {}
    def e4(S):
        v = 0
        for m in S: v |= 1 << idx4.setdefault(m, len(idx4))
        return v
    # colk[k][j] = R_k * q2[j] mod I
    colk = [[e4(red(mul(R, {q}))) for q in q2] for R in Rk]
    tgt = e4(Qr)
    cur = [0] * len(q2); g_prev = 0; found = None
    for step in range(1, 1 << d):
        g = step ^ (step >> 1); k = (g ^ g_prev).bit_length() - 1; g_prev = g
        ck = colk[k]
        cur = [a ^ b for a, b in zip(cur, ck)]
        bs = {}
        for j, v in enumerate(cur):
            c = 1 << j
            while v:
                h = v.bit_length() - 1
                if h in bs: v ^= bs[h][0]; c ^= bs[h][1]
                else: bs[h] = (v, c); break
        v = tgt; c = 0
        while v:
            h = v.bit_length() - 1
            if h in bs: v ^= bs[h][0]; c ^= bs[h][1]
            else: break
        if v == 0:
            R = set()
            for kk in range(d):
                if g >> kk & 1: R ^= Rk[kk]
            Rp = {q2[j] for j in range(len(q2)) if c >> j & 1}
            assert red(mul(R, Rp)) == Qr          # verified by multiplication
            found = (R, Rp); break
    if verbose:
        print("  %-28s quadric monomials mod I %3d, dim Ann %2d, product exists: %s" % (verbose, len(q2), d, found is not None))
    return found is not None, d

def part_graph():
    print("== GRAPH_STRENGTH_MOD_IDEAL.md")
    # gamma_j(Q_G) = sum over 2j-sets, and membership in I
    for N, edges in [(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]), (6, [(0, 1), (2, 3)]), (6, [])]:
        x, y, p, inI, Q = graph_data(N, edges)
        a = alpha(N, edges)
        for j in (1, 2, 3):
            g = gamma(Q, j)
            expect = set()
            for S in itertools.combinations(range(N), 2 * j):
                m = 0
                for i in S: m |= p[i]
                expect.add(m)
            assert g == expect
            assert (any(not inI(m) for m in g)) == (2 * j <= a)
    print("  gamma_j(Q_G) formula and the criterion 2j <= alpha: OK (3 graphs, j <= 3)")
    # all graphs on <= 5 vertices: bounds, parity, clique-cover corollary, Lemma C
    cnt = 0; tight = 0
    for N in range(1, 6):
        pairs = list(itertools.combinations(range(N), 2))
        for bits in range(1 << len(pairs)):
            edges = [pairs[k] for k in range(len(pairs)) if bits >> k & 1]
            a = alpha(N, edges); m = mr(N, edges)
            assert m % 2 == 0 and m >= 2 * (a // 2)
            assert (m <= 2) == complement_3colourable(N, edges)          # Lemma C
            cnt += 1; tight += (m == 2 * (a // 2))
    print("  all %d labelled graphs on <= 5 vertices: mr even, mr >= 2 floor(alpha/2), Lemma C: OK; mr = 2 floor(alpha/2) in %d" % (cnt, tight))
    # sigma_mod <= 1 exhaustive, all graphs on <= 4 vertices: compare with mr <= 2
    c4 = 0; sk = 0
    for N in range(2, 5):
        pairs = list(itertools.combinations(range(N), 2))
        for bits in range(1 << len(pairs)):
            edges = [pairs[k] for k in range(len(pairs)) if bits >> k & 1]
            f, _ = sigma_mod_le1(N, edges, maxd=(99 if mr(N, edges) <= 2 else 14))
            if f is None: sk += 1; continue
            assert f == (mr(N, edges) <= 2); c4 += 1
    print("  sigma_mod <= 1 iff mr <= 2 for %d graphs on 2..4 vertices (exhaustive search for the product; %d negative cases skipped, annihilator too large): OK" % (c4, sk), flush=True)
    cyc = lambda n: [(i, (i + 1) % n) for i in range(n)]
    f, d = sigma_mod_le1(5, cyc(5), "C5 (control, must exist)", maxd=99); assert f
    f, d = sigma_mod_le1(6, cyc(5), "C5 + isolated vertex", maxd=16)       # complement = wheel W5, chi = 4, alpha(G) = 3
    print("     (complement is the 5-wheel, not 3-colourable; mr = %d, alpha = %d; Claim X predicts False)", flush=True) if False else print("     (complement is the 5-wheel, not 3-colourable; mr = %d, alpha = %d; Claim X predicts False)" % (mr(6, cyc(5)), alpha(6, cyc(5))))
    r_w5 = f
    sys.stdout.flush()
    # (a control on the complement of C7 was dropped: the Gray-code search did not hit a product within minutes)
    t0 = time.time()
    f, d = sigma_mod_le1(7, cyc(7), "C7")
    print("     (alpha = %d, mr = %d; file claims dim Ann = 14 and no product) %.0f s" % (alpha(7, cyc(7)), mr(7, cyc(7)), time.time() - t0))
    assert d == 14 and not f
    return r_w5

# ---------------------------------------------------------------- R009
def part_r009():
    print("== R009_DEFINITION.md")
    # d(0) = 4 trivial; n_min(t) <= 4t+4 arithmetic: floor(n/4) > t first at n = 4t+4
    for t in range(0, 50):
        n = next(n for n in range(1, 10 ** 4) if n // 4 > t); assert n == 4 * t + 4
    print("  least n with floor(n/4) > t is 4t+4: OK")

# ---------------------------------------------------------------- Q3
def q3_vars():
    names = [g + str(i) for g in "xyzw" for i in range(3)]
    return {nm: 1 << k for k, nm in enumerate(names)}
def Q3():
    v = q3_vars()
    return {v["x%d" % a] | v["y%d" % b] | v["z%d" % ((a + b) % 3)] | v["w%d" % ((a + 2 * b) % 3)] for a in range(3) for b in range(3)}

def part_q3(repo):
    print("== Q3_STRENGTH_STATUS.md, Q3_CASE_54.md")
    v = q3_vars(); Q = Q3()
    import re, os
    for fn in ("r332_Q3_t4_witness.txt", "r341_Q3_t4_second_witness.txt"):
        F = {}
        for line in open(os.path.join(repo, "experiments/a-strength", fn)):
            m = re.match(r"([AB]\d) = (.*)", line)
            if m:
                F[m.group(1)] = set()
                for term in m.group(2).split(" + "):
                    a, b = term[:2], term[2:]
                    F[m.group(1)] ^= {v[a] | v[b]}
        tot = set()
        for i in range(1, 5): tot ^= mul(F["A%d" % i], F["B%d" % i])
        assert tot == Q
        print("  %s: four products multiply to Q_3: OK" % fn)
    # counts
    assert 2 * 3 * comb(12, 2) == 396 and comb(12, 4) == 495 and 2 * 4 * comb(12, 2) == 528
    D = lambda t, N: t * (2 * N - 2 * t - 1)
    assert (D(3, 66), D(4, 66), D(5, 66)) == (375, 492, 605)
    assert D(3, 55) == 309 and comb(11, 4) == 330 and D(2, 45) == 170 and D(3, 45) == 249 and comb(10, 4) == 210
    def n_alt(N, s, q=2):          # number of alternating N x N matrices of rank exactly 2s over F_q
        num = q ** (s * (s - 1))
        for i in range(2 * s): num *= q ** (N - i) - 1
        den = 1
        for i in range(1, s + 1): den *= q ** (2 * i) - 1
        assert num % den == 0
        return num // den
    assert sum(n_alt(4, s) for s in range(3)) == 2 ** 6 and sum(n_alt(5, s) for s in range(3)) == 2 ** 10
    le = lambda N, t: sum(n_alt(N, s) for s in range(t + 1))
    p4 = Fraction(le(66, 4), 2 ** 495); p3 = Fraction(le(66, 3), 2 ** 495)
    print("  n = 12: P(sigma <= 4) <= %.4f (claim: sigma >= 5 with prob > 3/4), P(sigma <= 3) <= 2^-119 * %.4f (claim < 2^-119)" % (float(p4), float(p3 * 2 ** 119)))
    assert p4 < Fraction(1, 4) and p3 < Fraction(1, 2 ** 119)
    assert le(55, 3) < 2 ** 330          # n = 11: forms of strength >= 4 exist
    assert le(45, 2) < 2 ** 210          # n = 10: forms of strength >= 3 exist
    print("  n = 11: #lifts of rank <= 6 < 2^330 (strength >= 4 exists); n = 10: #lifts of rank <= 4 < 2^210: OK")
    print("  n = 10: #lifts of rank <= 6 / 2^210 = 2^%.1f (counting does NOT show that strength <= 3 is generic)" % (le(45, 3).bit_length() - 210))
    # fact 1 (linear extension), random test on 6 variables
    import random
    rnd = random.Random(1)
    n = 6; last = 1 << (n - 1)
    q2 = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n - 1), 2)]
    lin = [1 << a for a in range(n - 1)]
    for _ in range(200):
        A = [set(m for m in q2 if rnd.random() < .5) for _ in range(4)]
        c = [set(m for m in lin if rnd.random() < .5) for _ in range(4)]
        full = set()
        for i in (0, 2):
            full ^= mul(A[i] ^ mul({last}, c[i]), A[i + 1] ^ mul({last}, c[i + 1]))
        pure = mul(A[0], A[1]) ^ mul(A[2], A[3])
        iota = mul(c[0], A[1]) ^ mul(c[1], A[0]) ^ mul(c[2], A[3]) ^ mul(c[3], A[2])
        assert full == pure ^ mul({last}, iota)
    print("  fact 1 (one variable at a time is linear): identity OK on 200 random instances")
    # CASE_54 section 2: gamma_3(T(c)) nonzero exactly for c of weight one
    T = []
    for a in range(3):
        T.append({v["y%d" % b] | v["z%d" % ((a + b) % 3)] | v["w%d" % ((a + 2 * b) % 3)] for b in range(3)})
    top = 0
    for nm in v:
        if nm[0] != "x": top |= v[nm]
    res = {}
    for c in itertools.product((0, 1), repeat=3):
        if not any(c): continue
        Tc = set()
        for a in range(3):
            if c[a]: Tc ^= T[a]
        g3 = gamma(Tc, 3); res[c] = g3
        assert g3 in (set(), {top})
        assert (g3 == {top}) == (sum(c) in (1, 3)), c
    print("  gamma_3(T(c)) = top form for the 3 weight-one c AND for c = 111; 0 for the 3 weight-two c:")
    print("     so FOUR of the seven equations are inhomogeneous (the note says three): ERROR in Q3_CASE_54 section 2")
    # gamma_3(T + l C0) = gamma_3(T) + gamma_2(T) l C0, random
    wv = [v[nm] for nm in v if nm[0] != "x"]
    w2 = [a | b for a, b in itertools.combinations(wv, 2)]
    for _ in range(20):
        l = set(m for m in wv if rnd.random() < .5); C0 = set(m for m in w2 if rnd.random() < .2)
        Tc = T[0] ^ T[1] if rnd.random() < .5 else T[2]
        lhs = gamma(Tc ^ mul(l, C0), 3); rhs = gamma(Tc, 3) ^ mul(gamma(Tc, 2), mul(l, C0))
        assert lhs == rhs
    print("  gamma_3(T + l C_0) = gamma_3(T) + gamma_2(T) l C_0: OK on 20 random (l, C_0)")
    # section 4 gauge: A1(B1+u) + (A2 + beta A1)(B2 + alpha A1) = A1 B1 + A2 B2 for u = alpha A2 + beta B2
    allv = list(v.values()); a2 = [a | b for a, b in itertools.combinations(allv, 2)]
    for _ in range(20):
        A1, B1, A2, B2 = [set(m for m in a2 if rnd.random() < .15) for _ in range(4)]
        for al, be in itertools.product((0, 1), repeat=2):
            u = (A2 if al else set()) ^ (B2 if be else set())
            lhs = mul(A1, B1 ^ u) ^ mul(A2 ^ (A1 if be else set()), B2 ^ (A1 if al else set()))
            assert lhs == mul(A1, B1) ^ mul(A2, B2)
    print("  gauge change of section 4 preserves the sum of products: OK")

if __name__ == "__main__":
    repo = sys.argv[1] if len(sys.argv) > 1 else "../.."
    t0 = time.time()
    part_r009(); part_q3(repo); w5 = part_graph()
    print("C5 + isolated vertex admits a product modulo I:", w5)
    print("all assertions passed, %.0f s" % (time.time() - t0))
