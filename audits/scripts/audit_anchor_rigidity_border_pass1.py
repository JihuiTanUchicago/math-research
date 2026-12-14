#!/usr/bin/env python3
"""Audit script (run 233) for
proofs/HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md
(ChatGPT round 67).  Python 3 standard library only.

Exterior algebra over F2 = squarefree commutative algebra; a form is a set of
bitmask monomials.

T1  Lemma B: kernel dimension of multiplication by a quadratic C on Lambda^2,
    random C of rank 2, 4, 6, 8 in N = 6, 7, 8 (rank 2 is not in the lemma).
T2  Grassmann fact of Theorem C: every 4-dimensional subspace of Lambda^2 F2^N
    all of whose nonzero elements are decomposable lies in a star (N = 5, 6, 7;
    exhaustive up to GL: the first element is fixed to e0 ^ e1).
T3  The hypothesis 'n large' of Theorem C cannot be dropped entirely: for n = 4
    the complement map e_ij -> e_kl is injective, satisfies (1) with M = id,
    and is neither star-valued nor Lambda^2 g.
T4  Section 4: gamma_j(l B) = 0 and gamma_j(A B) = 0 for j >= 2; Theorem D on
    random sums of t products (t = 1, 2); the R63 bound sigma(aT) >= h_gamma(T)
    on random decompositions with sum A_i B_i = 0 (s = 2, 3).
T5  Theorem E, t = 1, 2: Q_*, sigma upper bound, gamma_{2t}(S), q_0, the
    coefficients of q(lambda) with the round 66 reference factors, q(1), the
    residue H; Q_* and q_0(1) against the fixed chart of round 66 (t = 1).
Usage: python3 audit_anchor_rigidity_border_pass1.py [seed]
"""
import sys, os, random, itertools, time, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r66", os.path.join(HERE, "audit_three_quotient_lift_pass1.py"))
r66 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r66)
mul, bits = r66.mul, r66.bits

def rank_ints(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v
                break
    return len(piv)

def vec(form, idx):
    v = 0
    for m in form:
        v |= 1 << idx.setdefault(m, len(idx))
    return v

def lin(n, rng, nonzero=True):
    while True:
        L = {1 << a for a in range(n) if rng.random() < 0.5}
        if L or not nonzero:
            return L

def quad(n, rng, dens=0.5):
    return {(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n) if rng.random() < dens}

def indep_lin(n, k, rng):
    while True:
        vs = [rng.randrange(1, 1 << n) for _ in range(k)]
        if rank_ints(vs) == k:
            return [{1 << a for a in bits(v)} for v in vs]

# ------------------------------------------------------------------ T1
def T1(rng):
    out = []
    for N in (6, 7, 8):
        pairs = [(1 << a) | (1 << b) for a in range(N) for b in range(a + 1, N)]
        for k in (1, 2, 3, 4):
            if 2 * k > N:
                continue
            dims = set()
            for _ in range(6):
                ls = indep_lin(N, 2 * k, rng)
                C = set()
                for j in range(k):
                    C ^= mul(ls[2 * j], ls[2 * j + 1])
                idx = {}
                rk = rank_ints([vec(mul(C, {m}), idx) for m in pairs])
                dims.add(len(pairs) - rk)
            exp = {1: 2 * N - 3, 2: 5}.get(k, 1)
            assert dims == {exp}, (N, k, dims)
            out.append("N=%d rank %d: %d" % (N, 2 * k, exp))
    print("T1 Lemma B kernel dimensions (6 random C each): " + "; ".join(out))

# ------------------------------------------------------------------ T2
def T2():
    for N in (5, 6, 7):
        def w(u, v):
            r = 0
            for a in bits(u):
                for b in bits(v):
                    if a != b:
                        r ^= 1 << (min(a, b) * N + max(a, b))
            return r
        plane = {}
        for u in range(1, 1 << N):
            for v in range(u + 1, 1 << N):
                plane.setdefault(w(u, v), frozenset((u, v, u ^ v)))
        D = set(plane)
        assert len(D) == (2 ** N - 1) * (2 ** N - 2) // 6
        a = w(1, 2)
        Na = sorted(b for b in D if b != a and (a ^ b) in D)
        found = bad = three = 0
        for i, b in enumerate(Na):
            for c in Na[i + 1:]:
                if c == a ^ b or (b ^ c) not in D or (a ^ b ^ c) not in D:
                    continue
                three += 1
                span3 = {a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}
                for d in Na:
                    if d <= c or d in span3:
                        continue
                    if all((d ^ s) in D for s in span3 if s != a):
                        found += 1
                        common = plane[a] & plane[b] & plane[c] & plane[d]
                        if not common:
                            bad += 1
        assert bad == 0 and found > 0
        print("T2 N=%d: %d decomposable bivectors; ordered-basis extensions of e0^e1 to an all-decomposable "
              "3-space: %d, to a 4-space: %d; 4-spaces without a common vector: %d" % (N, len(D), three, found, bad))

# ------------------------------------------------------------------ T3
def T3():
    n = 4
    pairs = [(1 << a) | (1 << b) for a in range(n) for b in range(a + 1, n)]
    L = {m: 15 ^ m for m in pairs}
    for A in pairs:
        for B in pairs:
            assert mul({L[A]}, {L[B]}) == mul({A}, {B})
    # image of the star e0 ^ V is {e23, e13, e12}: no common vector, and L(e01) = e23 is not v0 ^ v1
    # for vectors with L(e02) = v0 ^ v2 = e13, L(e03) = v0 ^ v3 = e12 (no common v0).
    print("T3 n=4: complement map e_ij -> e_kl is bijective, satisfies L(A)L(B) = AB on all basis pairs "
          "(so (1) holds with M = id, M != 0), and L(e0 ^ V) = span(e23, e13, e12) has no common vector: "
          "Theorem C is false for n = 4 (the note claims nothing for n <= 6)")

# ------------------------------------------------------------------ T4
def gammas(terms, jmax):
    """terms: list of forms w with Gamma(w) = 1 + u w (monomials, or products
    proved to have this property).  Returns [gamma_0 .. gamma_jmax] of the sum."""
    g = [set() for _ in range(jmax + 1)]
    g[0] = {0}
    for w in terms:
        for j in range(jmax, 0, -1):
            if g[j - 1]:
                g[j] ^= mul(g[j - 1], w)
    return g

def gam_form(F, jmax):
    return gammas([{m} for m in F], jmax)

def contract(v, F):
    """i_v for the covector v = sum of coordinate covectors in the mask v."""
    R = set()
    for a in bits(v):
        for m in F:
            if m >> a & 1:
                R ^= {m ^ (1 << a)}
    return R

def T4(rng):
    # gamma_j(lB) and gamma_j(AB)
    for _ in range(20):
        n = 9
        l, B = lin(n, rng), quad(n, rng)
        g = gam_form(mul(l, B), 3)
        assert not g[2] and not g[3]
        n = 8
        A, B = quad(n, rng), quad(n, rng)
        g = gam_form(mul(A, B), 2)
        assert not g[2]
    print("T4a gamma_2, gamma_3 of lB (n=9) and gamma_2 of AB (n=8) vanish: 20 random cases each")
    # Theorem D
    stats = {}
    for t, n, trials in ((1, 9, 30), (2, 15, 8)):
        nz = 0
        for _ in range(trials):
            Q = set()
            for _ in range(t):
                Q ^= mul(quad(n, rng, 0.3), quad(n, rng, 0.3))
            v = rng.randrange(1, 1 << n)
            g = gam_form(contract(v, Q), 2 * t + 1)
            assert not g[2 * t + 1]
            nz += bool(g[2 * t])
        stats[t] = (n, trials, nz)
    print("T4b Theorem D: gamma_{2t+1}(i_v Q) = 0 for random Q = sum of t products, random v: "
          + "; ".join("t=%d n=%d: %d cases (gamma_{2t} nonzero in %d)" % (t, *stats[t]) for t in stats))
    # contraction is a derivation (used in the proof)
    for _ in range(20):
        n = 8
        A, B, v = quad(n, rng), quad(n, rng), rng.randrange(1, 1 << n)
        assert contract(v, mul(A, B)) == mul(contract(v, A), B) ^ mul(A, contract(v, B))
    # R63 bound: aT = sum (A_i + a l_i)(B_i + a m_i), sum A_i B_i = 0  =>  gamma_j(T) = 0 for j > s
    res = []
    for s, n, trials in ((2, 9, 20), (3, 12, 6)):
        nz = 0
        for _ in range(trials):
            A = [quad(n, rng, 0.25) for _ in range(s)]
            # B_i = sum_j c_ij A_j with c symmetric (a syzygy in characteristic 2), plus for s = 3
            # sometimes the non-Koszul relation xy.zw + xz.yw = 0
            c = [[0] * s for _ in range(s)]
            for i in range(s):
                for j in range(i, s):
                    c[i][j] = c[j][i] = rng.randrange(2)
            B = []
            for i in range(s):
                Bi = set()
                for j in range(s):
                    if c[i][j]:
                        Bi ^= A[j]
                B.append(Bi)
            if rng.random() < 0.5:
                x, y, z, w = [1 << a for a in rng.sample(range(n), 4)]
                A[0], B[0], A[1], B[1] = {x | y}, {z | w}, {x | z}, {y | w}
                if s == 3:
                    B[2] = set() if rng.random() < 0.5 else set(A[2])
            P = set()
            for i in range(s):
                P ^= mul(A[i], B[i])
            assert not P
            ls = [lin(n, rng) for _ in range(s)]
            ms = [lin(n, rng) for _ in range(s)]
            T = set()
            for i in range(s):
                T ^= mul(ls[i], B[i]) ^ mul(ms[i], A[i])
            g = gam_form(T, s + 1)
            assert not g[s + 1]
            nz += bool(g[s])
        res.append("s=%d n=%d: %d cases (gamma_s nonzero in %d)" % (s, n, trials, nz))
    print("T4c R63 bound over F2: gamma_{s+1}(T) = 0: " + "; ".join(res))

# ------------------------------------------------------------------ T5
def T5():
    for t in (1, 2):
        r = 2 * t
        n, p, R, Xmasks = r66.reference(r)
        assert n == 48 * t * t + 28 * t
        co = lambda k: 1 << k
        a = co(0)
        b, c, d, e, f, g = ([co(1 + 6 * i + k) for i in range(t)] for k in range(6))
        A0 = [{a | b[i]} for i in range(t)]
        B0 = [{a | c[i]} for i in range(t)]
        C = [{f[i] | g[i]} for i in range(t)]
        Dd = [{d[i] | e[i]} for i in range(t)]
        S = set()
        for i in range(t):
            S ^= {b[i] | d[i] | e[i], c[i] | f[i] | g[i]}
        Qs = mul({a}, S)
        assert len(Qs) == 2 * t
        up = set()
        for i in range(t):
            up ^= mul(A0[i], Dd[i]) ^ mul(B0[i], C[i])
        assert up == Qs                                   # 2t products
        gS = gam_form(S, 2 * t)
        assert len(gS[2 * t]) == 1                         # gamma_{2t}(S) = product of the monomials
        assert contract(a, Qs) == S
        # q_0
        c0 = set(); c1 = set(); c2 = set()
        for i in range(t):
            c0 ^= mul(A0[i], B0[i]); c1 ^= mul(A0[i], Dd[i]) ^ mul(C[i], B0[i]); c2 ^= mul(C[i], Dd[i])
        assert not c0 and c1 == Qs
        q0_1 = Qs ^ c2
        # q(lambda)
        coef = [set() for _ in range(5)]
        for i in range(t):
            E = R[2 * i] ^ A0[i] ^ C[i]
            F = R[2 * i + 1] ^ B0[i] ^ Dd[i]
            Ai, Bi = [A0[i], C[i], E], [B0[i], Dd[i], F]
            assert Ai[0] ^ Ai[1] ^ Ai[2] == R[2 * i] and Bi[0] ^ Bi[1] ^ Bi[2] == R[2 * i + 1]
            for x in range(3):
                for y in range(3):
                    coef[x + y] ^= mul(Ai[x], Bi[y])
        Q0 = r66.paired(R)
        assert not coef[0] and coef[1] == Qs
        assert coef[1] ^ coef[2] ^ coef[3] ^ coef[4] == Q0
        # residue
        idx = {}
        fac = [vec(x, idx) for x in A0 + B0]
        assert rank_ints(fac) == 2 * t
        H_mu = set()
        for i in range(t):
            H_mu ^= mul(A0[i], B0[i])
        assert not H_mu
        print("T5 t=%d n=%d (a, b_i, ... = coordinates 0..%d, inside X_1 of the reference): constant numerator 0, "
              "linear coefficient = Q_* (%d monomials), q(1) = reference quartic (%d monomials); monomials of the "
              "coefficients of lambda^0..3 of q: %s; gamma_%d(S) is one monomial; residue factors independent (rank %d)"
              % (t, n, 6 * t, len(Qs), len(Q0), [len(x) for x in coef[1:]], 2 * t, 2 * t))
        if t == 1:
            ctx = r66.Ctx(n)
            st, dat = r66.reconstruct(ctx, Q0, Xmasks, r, p, None)
            assert st == "chart" and dat["ok"]
            chart = dat["chart"]
            st1, _ = r66.reconstruct(ctx, Qs, Xmasks, r, p, chart)
            st2, _ = r66.reconstruct(ctx, q0_1, Xmasks, r, p, chart)
            assert st1 != "chart"
            print("   fixed chart of round 66 (pivots chosen at the reference point): reference -> on chart, lift "
                  "verified; Q_* = q(0) -> '%s'; q_0(1) = Q_* + sum C_i D_i -> '%s'" % (st1, st2))

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 67
    rng = random.Random(seed)
    t0 = time.time()
    T1(rng); T2(); T3(); T4(rng); T5()
    print("ALL PASS (seed %d, %.0f s)" % (seed, time.time() - t0))
