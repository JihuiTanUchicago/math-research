#!/usr/bin/env python3
"""Second AI audit, pass 1, of proofs/HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH_CHATGPT.md
(ChatGPT round 52).  Standard library only.  Exact rational arithmetic (fractions) for
Sections 4 to 6, GF(2) and GF(2^8) for Sections 2 and 3.

T1  Theorem A (clause flags) on random k-CNFs, control: parity is not recovered.
T2  affine-hull control of Section 2.
T3  Section 3, Step 1: every width-2 OBDD is an arithmetic read-once formula over F_2;
    its polynomial is the multilinear extension of the table (checked at GF(2^8) points
    with the streaming formula of Step 3).
T4  Lemma C on random independent multilinear families, exact, formal point replaced by a
    random integer point; sharpness for r = 2; an instance in characteristic 2.
T5  streaming sign rule for the jets J_I.
T6  Theorem D: min(rank H_S(z), w+1) = min(rank C_S, w+1) for every cut S, exact over Q;
    control: the point z = 0 fails.
T7  Theorem E: exact reconstruction from jets of order <= 2w+1 in the true order and in
    another good order found by Algorithm 1; control without the (b - z_j) term.
T8  Section 6: Algorithm 2 against Algorithm 1; number of vertex tests against 4^n.
"""
import itertools, random, sys
from fractions import Fraction

rng = random.Random(52)


def popc(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- generic helpers
def rank_q(rows):
    """exact rank of an integer / Fraction matrix"""
    m = [[Fraction(v) for v in r] for r in rows]
    rk = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pr = m[rk]
        for i in range(rk + 1, len(m)):
            if m[i][c] != 0:
                fct = m[i][c] / pr[c]
                m[i] = [a - fct * b for a, b in zip(m[i], pr)]
        rk += 1
        if rk == len(m):
            break
    return rk


def solve_q(a, b):
    """solve a x = b, a square invertible (Fractions)"""
    n = len(a)
    m = [[Fraction(v) for v in a[i]] + [Fraction(b[i])] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if m[i][c] != 0)
        m[c], m[piv] = m[piv], m[c]
        inv = 1 / m[c][c]
        m[c] = [v * inv for v in m[c]]
        for i in range(n):
            if i != c and m[i][c] != 0:
                fct = m[i][c]
                m[i] = [x - fct * y for x, y in zip(m[i], m[c])]
    return [m[i][n] for i in range(n)]


def random_obdd(n, w):
    """returns (order, table); table[a] with bit i of a = variable i"""
    order = list(range(n))
    rng.shuffle(order)
    trans = [[(rng.randrange(w), rng.randrange(w)) for _ in range(w)] for _ in range(n)]
    acc = [rng.randrange(2) for _ in range(w)]
    table = []
    for a in range(1 << n):
        s = 0
        for lay, v in enumerate(order):
            s = trans[lay][s][(a >> v) & 1]
        table.append(acc[s])
    return order, table, trans, acc


def coeffs(table, n):
    """integer multilinear coefficients c[A] with f = sum_A c[A] x^A"""
    c = list(table)
    for i in range(n):
        bit = 1 << i
        for a in range(1 << n):
            if a & bit:
                c[a] -= c[a ^ bit]
    return c


def subsets_of(mask, maxsize):
    bits = [i for i in range(mask.bit_length()) if (mask >> i) & 1]
    out = []
    for k in range(0, min(maxsize, len(bits)) + 1):
        for comb in itertools.combinations(bits, k):
            m = 0
            for i in comb:
                m |= 1 << i
            out.append(m)
    return out


class Jets:
    """J_I = (partial_I f)(z), computed from the coefficients, memoised"""

    def __init__(self, c, n, z):
        self.c, self.n, self.z, self.memo = c, n, z, {}
        self.mono = [1] * (1 << n)
        for a in range(1, 1 << n):
            low = (a & -a).bit_length() - 1
            self.mono[a] = self.mono[a & (a - 1)] * z[low]

    def __call__(self, I):
        if I not in self.memo:
            full = (1 << self.n) - 1
            rest = full ^ I
            tot = 0
            sub = rest
            while True:
                cc = self.c[I | sub]
                if cc:
                    tot += cc * self.mono[sub]
                if sub == 0:
                    break
                sub = (sub - 1) & rest
            self.memo[I] = tot
        return self.memo[I]


def cut_rank(c, n, S):
    full = (1 << n) - 1
    rows = subsets_of(S, n)
    cols = subsets_of(full ^ S, n)
    return rank_q([[c[a | b] for b in cols] for a in rows])


def H_matrix(jets, n, S, w):
    full = (1 << n) - 1
    rows = subsets_of(S, w)
    cols = subsets_of(full ^ S, w)
    return rows, cols, [[jets(a | b) for b in cols] for a in rows]


# ---------------------------------------------------------------- T1
def t1():
    n = 6
    for k in (2, 3):
        clauses = []
        for j in range(k + 1):
            for vs in itertools.combinations(range(n), j):
                for signs in itertools.product((0, 1), repeat=j):
                    clauses.append(tuple(zip(vs, signs)))  # literal (v, s) true iff bit v == s
        assert len(clauses) == sum(2 ** j * len(list(itertools.combinations(range(n), j))) for j in range(k + 1))

        def recover(table):
            alive = [True] * len(clauses)
            for a in range(1 << n):  # one pass
                if table[a]:
                    for ci, cl in enumerate(clauses):
                        if alive[ci] and not any(((a >> v) & 1) == s for v, s in cl):
                            alive[ci] = False
            surv = [cl for ci, cl in enumerate(clauses) if alive[ci]]
            return [int(all(any(((a >> v) & 1) == s for v, s in cl) for cl in surv)) for a in range(1 << n)]

        for trial in range(60):
            m = rng.randrange(0, 9)
            cnf = []
            for _ in range(m):
                width = rng.randrange(0 if trial == 0 else 1, k + 1)
                vs = rng.sample(range(n), width)
                cnf.append([(v, rng.randrange(2)) for v in vs])
            table = [int(all(any(((a >> v) & 1) == s for v, s in cl) for cl in cnf)) for a in range(1 << n)]
            assert recover(table) == table
        zero = [0] * (1 << n)
        assert recover(zero) == zero
        par = [popc(a) & 1 for a in range(1 << n)]
        assert recover(par) != par and all(recover(par))  # control: no clause survives
    print("T1 ok: Theorem A recovers 120 random k-CNFs (n = 6, k = 2, 3) and f = 0; control: on parity no clause survives")


# ---------------------------------------------------------------- T2
def t2():
    n = 7
    for trial in range(200):
        dim = rng.randrange(0, n + 1)
        base = rng.randrange(1 << n)
        gens = [rng.randrange(1 << n) for _ in range(dim)]
        sup = {base}
        for g in gens:
            sup |= {x ^ g for x in sup}
        first, basis = None, []  # echelon basis of differences
        for a in range(1 << n):
            if a in sup:
                if first is None:
                    first = a
                    continue
                d = a ^ first
                for b in basis:
                    d = min(d, d ^ b)
                if d:
                    basis.append(d)
                    basis.sort(reverse=True)
        hull = {first}
        for b in basis:
            hull |= {x ^ b for x in hull}
        assert hull == sup
    print("T2 ok: affine hull from one positive address and an echelon basis of differences (200 random affine supports)")


# ---------------------------------------------------------------- T3
def gf_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x100:
            a ^= 0x11B
    return r


def t3():
    # all 16 gates g(s, a) = c0 + c1 s + c2 a + c3 s a; if c3 = 1 it is (s + c2)(a + c1) + c0 + c1 c2
    for g in range(16):
        tt = {(s, a): (g >> (2 * s + a)) & 1 for s in (0, 1) for a in (0, 1)}
        c0 = tt[0, 0]
        c1 = c0 ^ tt[1, 0]
        c2 = c0 ^ tt[0, 1]
        c3 = c0 ^ c1 ^ c2 ^ tt[1, 1]
        for s in (0, 1):
            for a in (0, 1):
                if c3:
                    v = ((s ^ c2) & (a ^ c1)) ^ c0 ^ (c1 & c2)
                else:
                    v = c0 ^ (c1 & s) ^ (c2 & a)
                assert v == tt[s, a]
    n = 8
    checked = 0
    for trial in range(60):
        order, table, trans, acc = random_obdd(n, 2)
        # read-once formula along the order: state polynomial as list of (op) evaluated over GF(2^8)
        layers = []
        for lay in range(n):
            tt = {(s, a): trans[lay][s][a] for s in (0, 1) for a in (0, 1)}
            c0 = tt[0, 0]
            c1 = c0 ^ tt[1, 0]
            c2 = c0 ^ tt[0, 1]
            c3 = c0 ^ c1 ^ c2 ^ tt[1, 1]
            layers.append((c0, c1, c2, c3))
        o0 = acc[0]
        o1 = acc[0] ^ acc[1]

        def rof(q):  # q: field point, each variable used once, state used once per layer
            s = 0
            for lay, v in enumerate(order):
                c0, c1, c2, c3 = layers[lay]
                if c3:
                    s = gf_mul(s ^ c2, q[v] ^ c1) ^ c0 ^ (c1 & c2)
                else:
                    s = c0 ^ (s if c1 else 0) ^ (q[v] if c2 else 0)
            return o0 ^ (s if o1 else 0)

        for a in range(1 << n):
            assert rof([(a >> i) & 1 for i in range(n)]) == table[a]
        for _ in range(4):
            q = [rng.randrange(256) for _ in range(n)]
            acc_v = 0
            for a in range(1 << n):  # streaming accumulator of Step 3
                if table[a]:
                    t = 1
                    for i in range(n):
                        t = gf_mul(t, q[i] if (a >> i) & 1 else q[i] ^ 1)
                    acc_v ^= t
            assert acc_v == rof(q)
            checked += 1
    print("T3 ok: 16 gates as affine images of a sum or product; 60 random width-2 OBDDs (n = 8) equal their read-once "
          "formula on the cube and at %d points of GF(2^8) through the streaming formula" % checked)


# ---------------------------------------------------------------- T4
def t4():
    done = 0
    for trial in range(150):
        n = rng.randrange(2, 6)
        r = rng.randrange(1, 5)
        while True:
            gs = [[rng.randrange(-2, 3) if rng.random() < 0.5 else 0 for _ in range(1 << n)] for _ in range(r)]
            if rank_q(gs) == r:
                break
        z = [rng.randrange(1, 10 ** 6) for _ in range(n)]
        js = [Jets(g, n, z) for g in gs]
        full = (1 << n) - 1
        vecs = [[j(I) for j in js] for I in subsets_of(full, r - 1)]
        assert rank_q(vecs) == r
        done += 1
    # sharpness for r = 2: g = (1, x_1), order 0 gives rank 1
    js = [Jets([1, 0], 1, [5]), Jets([0, 1], 1, [5])]
    assert rank_q([[j(0) for j in js]]) == 1 and rank_q([[j(I) for j in js] for I in (0, 1)]) == 2
    # the proof does not use characteristic 0: same statement over F_p with p = 2 and a point in GF(2^8)
    # (rank over GF(2^8) by elimination)
    def rank_gf(rows):
        m = [list(r) for r in rows]
        rk = 0
        for c in range(len(m[0])):
            piv = next((i for i in range(rk, len(m)) if m[i][c]), None)
            if piv is None:
                continue
            m[rk], m[piv] = m[piv], m[rk]
            # inverse by brute force
            inv = next(x for x in range(1, 256) if gf_mul(x, m[rk][c]) == 1)
            m[rk] = [gf_mul(inv, v) for v in m[rk]]
            for i in range(len(m)):
                if i != rk and m[i][c]:
                    f = m[i][c]
                    m[i] = [a ^ gf_mul(f, b) for a, b in zip(m[i], m[rk])]
            rk += 1
        return rk
    ok2 = 0
    for trial in range(60):
        n, r = 4, 3
        while True:
            gs = [[rng.randrange(2) for _ in range(1 << n)] for _ in range(r)]
            if rank_gf(gs) == r:
                break
        z = [rng.randrange(2, 256) for _ in range(n)]
        vecs = []
        for I in subsets_of(15, r - 1):
            row = []
            for g in gs:
                tot = 0
                rest = 15 ^ I
                for sub in range(16):
                    if sub & ~rest:
                        continue
                    if g[I | sub]:
                        t = 1
                        for i in range(n):
                            if (sub >> i) & 1:
                                t = gf_mul(t, z[i])
                        tot ^= t
                row.append(tot)
            vecs.append(row)
        ok2 += rank_gf(vecs) == r
    assert ok2 >= 57  # random point of a field with 256 elements: failures have probability <= r n / 254 each
    print("T4 ok: Lemma C, rank r from derivatives of order <= r - 1 on %d random families over Q; sharp for r = 2; "
          "characteristic 2 with a point in GF(2^8): %d of 60" % (done, ok2))


# ---------------------------------------------------------------- T5
def t5():
    n = 6
    for trial in range(20):
        table = [rng.randrange(2) for _ in range(1 << n)]
        c = coeffs(table, n)
        z = [rng.randrange(1, 1000) for _ in range(n)]
        jets = Jets(c, n, z)
        for I in rng.sample(range(1 << n), 20):
            tot = 0
            for a in range(1 << n):  # streaming rule: +1 / -1 on differentiated coordinates
                if table[a]:
                    t = 1
                    for i in range(n):
                        bit = (a >> i) & 1
                        if (I >> i) & 1:
                            t *= 1 if bit else -1
                        else:
                            t *= z[i] if bit else 1 - z[i]
                    tot += t
            assert tot == jets(I)
    print("T5 ok: streaming sign rule gives the jets J_I (20 tables, n = 6, 400 pairs (table, I))")


# ---------------------------------------------------------------- T6
def t6():
    total = 0
    trunc = 0
    for (n, w, kinds) in ((6, 1, 6), (8, 2, 6), (8, 3, 3)):
        R = 12 * 2 ** n * (w + 1) * n
        R = 1 << (R - 1).bit_length()
        for trial in range(kinds):
            if trial % 3 == 0:
                table = [rng.randrange(2) for _ in range(1 << n)]  # arbitrary table: ranks exceed w
            elif trial % 3 == 1:
                _, table, _, _ = random_obdd(n, w)
            else:
                _, table, _, _ = random_obdd(n, w + 2)
            c = coeffs(table, n)
            z = [rng.randrange(R) for _ in range(n)]
            jets = Jets(c, n, z)
            for S in range(1 << n):
                rc = cut_rank(c, n, S)
                _, _, H = H_matrix(jets, n, S, w)
                rh = rank_q(H)
                assert rh <= rc
                assert min(rh, w + 1) == min(rc, w + 1), (n, w, S, rc, rh)
                total += 1
                trunc += rc > w + 1
    # control: at z = 0 the jets of order <= 2w of a table of high degree vanish
    n, w = 6, 1
    table = [1 if a == (1 << n) - 1 else 0 for a in range(1 << n)]  # f = x_1 ... x_6
    c = coeffs(table, n)
    jets0 = Jets(c, n, [0] * n)
    bad = sum(min(rank_q(H_matrix(jets0, n, S, w)[2]), w + 1) != min(cut_rank(c, n, S), w + 1) for S in range(1 << n))
    assert bad == 1 << n
    print("T6 ok: truncated ranks from the jet sketch equal min(rank C_S, w+1) on %d (table, cut) pairs, exact over Q "
          "(%d of them with rank C_S > w+1); control z = 0 fails on all %d cuts of x_1...x_6" % (total, trunc, bad))


# ---------------------------------------------------------------- T7
def pick_minor(rows, cols, H):
    """row and column index lists of an invertible minor of full rank"""
    r = rank_q(H) if H and H[0] else 0
    ri = []
    for i in range(len(rows)):
        if len(ri) == r:
            break
        if rank_q([H[k] for k in ri + [i]]) == len(ri) + 1:
            ri.append(i)
    ci = []
    for j in range(len(cols)):
        if len(ci) == r:
            break
        if rank_q([[H[i][k] for k in ci + [j]] for i in ri]) == len(ci) + 1:
            ci.append(j)
    return [rows[i] for i in ri], [cols[j] for j in ci]


def reconstruct(jets, n, w, order, z, drop_term=False):
    """Theorem E.  Returns evaluator table, or None if f = 0."""
    prefix = [0]
    for v in order:
        prefix.append(prefix[-1] | (1 << v))
    sel = []
    for i in range(n + 1):
        rows, cols, H = H_matrix(jets, n, prefix[i], w)
        I, J = pick_minor(rows, cols, H)
        if i == 0 and not I:
            return None
        assert len(I) <= w and len(I) >= 1
        sel.append((I, J))
    mats = []
    for i in range(1, n + 1):
        j = order[i - 1]
        Iprev = sel[i - 1][0]
        I, J = sel[i]
        A = [[Fraction(jets(Ik | Jh)) for Ik in I] for Jh in J]  # equations indexed by h, unknowns by k
        layer = []
        for b in (0, 1):
            mat = []
            for Il in Iprev:
                rhs = [jets(Il | Jh) + (0 if drop_term else (b - z[j]) * jets(Il | Jh | (1 << j))) for Jh in J]
                mat.append(solve_q(A, rhs))
            layer.append(mat)
        mats.append(layer)
    final = [Fraction(jets(Ik)) for Ik in sel[n][0]]
    out = []
    for a in range(1 << n):
        vec = [Fraction(1)]
        for i in range(n):
            m = mats[i][(a >> order[i]) & 1]
            vec = [sum(vec[l] * m[l][k] for l in range(len(vec))) for k in range(len(m[0]))]
        out.append(sum(x * y for x, y in zip(vec, final)))
    return out


def good_sets(jets, n, w):
    return [rank_q(H_matrix(jets, n, S, w)[2]) <= w for S in range(1 << n)]


def algorithm1(good, n):
    gp = [False] * (1 << n)
    par = [None] * (1 << n)
    gp[0] = good[0]
    for S in sorted(range(1, 1 << n), key=popc):
        if good[S]:
            for i in range(n):
                if (S >> i) & 1 and gp[S ^ (1 << i)]:
                    gp[S], par[S] = True, i
                    break
    full = (1 << n) - 1
    if not gp[full]:
        return None
    order = []
    S = full
    while S:
        order.append(par[S])
        S ^= 1 << par[S]
    return order[::-1]


def t7():
    n = 7
    evals = 0
    alt = 0
    ctrl_fail = 0
    zero_seen = 0
    for w in (2, 3):
        R = 1 << (12 * 2 ** n * (w + 1) * n - 1).bit_length()
        for trial in range(24):
            order, table, _, _ = random_obdd(n, w)
            if trial == 0:
                table = [0] * (1 << n)
            c = coeffs(table, n)
            z = [rng.randrange(R) for _ in range(n)]
            jets = Jets(c, n, z)
            rec = reconstruct(jets, n, w, order, z)
            if rec is None:
                assert not any(table)
                zero_seen += 1
                continue
            assert rec == table
            evals += 1 << n
            assert max(popc(I) for I in jets.memo) <= 2 * w + 1  # only jets of order <= 2w+1 were read
            order2 = algorithm1(good_sets(jets, n, w), n)
            assert order2 is not None
            if order2 != order:
                alt += 1
                assert reconstruct(jets, n, w, order2, z) == table
                evals += 1 << n
            if any(table) and not all(table):
                ctrl_fail += reconstruct(jets, n, w, order, z, drop_term=True) != table
    assert ctrl_fail > 0
    print("T7 ok: Theorem E reconstructs width-2 and width-3 OBDD tables (n = 7) exactly: %d Boolean evaluations, "
          "%d reconstructions in a second good order, %d zero tables detected; control without the (b - z_j) term "
          "fails %d times; no jet of order > 2w+1 read" % (evals, alt, zero_seen, ctrl_fail))


# ---------------------------------------------------------------- T8
def t8():
    worst = 0.0
    cases = 0

    def run(good, n):
        counter = [0]

        def path(U, V):
            k = popc(V ^ U)
            if k <= 1:
                counter[0] += 1
                if good[U] and good[V]:
                    return [i for i in range(n) if ((V ^ U) >> i) & 1]
                return None
            free = [i for i in range(n) if ((V ^ U) >> i) & 1]
            for comb in itertools.combinations(free, k // 2):
                W = U
                for i in comb:
                    W |= 1 << i
                counter[0] += 1
                if not good[W]:
                    continue
                p1 = path(U, W)
                if p1 is None:
                    continue
                p2 = path(W, V)
                if p2 is not None:
                    return p1 + p2
            return None

        res = path(0, (1 << n) - 1)
        return res, counter[0]

    def valid(order, good, n):
        S = 0
        if not good[0]:
            return False
        for v in order:
            S |= 1 << v
            if not good[S]:
                return False
        return S == (1 << n) - 1 and len(order) == n

    for n in (4, 5, 6, 7, 8):
        for trial in range(120):
            mode = trial % 4
            if mode == 0:
                good = [rng.random() < 0.6 for _ in range(1 << n)]
            elif mode == 1:  # one planted path plus noise
                good = [rng.random() < 0.3 for _ in range(1 << n)]
                perm = list(range(n))
                rng.shuffle(perm)
                S = 0
                good[0] = True
                for v in perm:
                    S |= 1 << v
                    good[S] = True
            elif mode == 2:  # adversarial: everything good except the top set
                good = [True] * (1 << n)
                good[-1] = False
            else:  # all good below the top layer, top layer blocked
                good = [popc(S) != n - 1 for S in range(1 << n)]
            o1 = algorithm1(good, n)
            o2, cnt = run(good, n)
            assert (o1 is None) == (o2 is None)
            if o2 is not None:
                assert valid(o2, good, n) and valid(o1, good, n)
            worst = max(worst, cnt / 4 ** n)
            cases += 1
    assert worst <= 1.0
    print("T8 ok: Algorithm 2 agrees with Algorithm 1 on %d subset families (n = 4..8) and returns valid orders; "
          "vertex tests at most %.3f * 4^n" % (cases, worst))


if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5(); t6(); t7(); t8()
    print("ALL TESTS PASSED")
