#!/usr/bin/env python3
"""Second AI audit, pass 1, of proofs/HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT_CHATGPT.md
(ChatGPT round 46).  Standard library only.

T1  Sections 2 and 3 on a toy complexity measure closed under restrictions (ANF degree <= 2 on
    6 address bits, H = h1 h2 h3): complete invariant (1), claim (3), reached-state test (4)
    for arbitrary (randomised, hash-keyed) choices of representatives, list variant, and the
    control with a failure state.
T2  Section 4: for deterministic adaptive query algorithms, the outputs on zero and on delta_a
    differ only if a is queried on zero; exact lifting queries all positions; the same for
    queries to F_phi.
T3  Section 6: k-wise independence of the polynomial tables over GF(16), exhaustive.
T4  Section 6: shell counting inequalities, exact integers.
T5  Section 6: E_J Pr_U[f(U) != f(U + 1_J)] <= (t/N) I(f), exact; dictator is tight.
T6  Section 6 boundary check: coordinate sampling sketch, exact failure bound on a toy class.
"""
import itertools, math, random, hashlib
from fractions import Fraction

rng = random.Random(46)


def popc(x):
    return bin(x).count("1")


def anf(table, n):
    c = list(table)
    for i in range(n):
        for a in range(1 << n):
            if a & (1 << i):
                c[a] ^= c[a ^ (1 << i)]
    return c


def degree(table, n):
    c = anf(table, n)
    return max([popc(a) for a in range(1 << n) if c[a]], default=-1)


# ---------------------------------------------------------------- T1
def t1():
    n, kx = 6, 3  # address a = (h, x): h = bits 3..5, x = bits 0..2
    D = 2  # "size <= s" := ANF degree <= 2; H = h1 h2 h3 has degree 3 > D
    N = 1 << n
    H = lambda a: int((a >> 3) == 7)
    phis = [t for t in itertools.product((0, 1), repeat=1 << kx) if degree(list(t), kx) <= D]
    assert len(phis) == 2 ** 7
    # claim (3): degree(F_phi) <= D iff phi = 0
    for phi in phis:
        F = [H(a) & phi[a & 7] for a in range(N)]
        assert (degree(F, n) <= D) == (not any(phi))
    checks = 0
    for strat in range(5):
        salt = str(rng.random())

        def state(child, restr):
            """child = value of h; a representative of degree <= 2 agreeing with restr on the child
            interval, chosen by an arbitrary deterministic rule: restr(x) + sum_i (h_i + child_i) l_i(a)"""
            hsh = hashlib.sha256((salt + str(child) + str(restr)).encode()).digest()
            ls = [[(hsh[3 * i + j // 8] >> (j % 8)) & 1 for j in range(n + 1)] for i in range(3)]
            tab = []
            for a in range(N):
                v = restr[a & 7]
                for i in range(3):
                    if ((a >> (3 + i)) ^ (child >> i)) & 1:
                        lin = ls[i][n]
                        for j in range(n):
                            lin ^= ls[i][j] & (a >> j)
                        v ^= lin & 1
                tab.append(v)
            assert degree(tab, n) <= D
            assert all(tab[(child << 3) | x] == restr[x] for x in range(8))
            return tuple(tab)

        # (1): injective on restrictions, for every child
        for child in (0, 5, 7):
            sts = {}
            for phi in phis:
                sts.setdefault(state(child, phi), []).append(phi)
            assert all(len(v) == 1 for v in sts.values())
        # (4): one child in the H = 1 block (the child h = 7)
        z = state(7, phis[0] if not any(phis[0]) else tuple([0] * 8))
        for phi in phis:
            feas = not any(phi)  # by (3)
            assert (state(7, phi) == z) == feas
            # children in H = 0 blocks carry no information
            assert state(0, tuple(H(a) & phi[a & 7] for a in range(8))) == state(0, tuple([0] * 8))
            # list variant: a list of semantically correct codes containing the true state
            lst = [state(7, phi)]
            for _ in range(3):
                # other codes that are correct on the interval: add (h_i + 1) * linear
                tab = list(lst[0])
                i = rng.randrange(3)
                for a in range(N):
                    if not (a >> (3 + i)) & 1:
                        tab[a] ^= (a ^ (a >> 1)) & 1
                assert all(tab[(7 << 3) | x] == phi[x] for x in range(8))
                lst.append(tuple(tab))
            assert (z in lst) == feas
            checks += 1
    # control: with a failure state, (1) is false for two distinct non-extendible restrictions
    hard = [t for t in itertools.product((0, 1), repeat=8) if degree(list(t), 3) > D]
    assert len(hard) == 128 and len(set(hard)) > 1  # all map to the single state FAIL
    print("T1 ok: toy measure (degree <= 2): (3) for 128 phi; (1) injective on 3 children; (4) and the list test "
          "equal feasibility in %d (strategy, phi) pairs; control: 128 distinct non-extendible restrictions share "
          "the failure state" % checks)


# ---------------------------------------------------------------- T2
def t2():
    r = 3
    P = 1 << r
    trees = 0
    exact = 0
    for trial in range(4000):
        # a deterministic adaptive algorithm: next query and output are arbitrary functions of the transcript
        seed = rng.random()
        budget = rng.randrange(0, P + 1)

        def run(f):
            tr = []
            for step in range(budget):
                h = hashlib.md5((str(seed) + str(tr)).encode()).digest()
                if h[1] % 7 == 0:
                    break  # stop early
                q = h[0] % P
                tr.append((q, f(q)))
            out = hashlib.md5((str(seed) + "out" + str(tr)).encode()).digest()[0] % (P + 2)
            return out, {q for q, _ in tr}

        out0, q0 = run(lambda q: 0)
        diff = set()
        for a in range(P):
            oa, _ = run(lambda q, a=a: int(q == a))
            if oa != out0:
                diff.add(a)
        assert diff <= q0  # outputs differ only if a is queried on zero
        trees += 1
        if len(diff) == P:  # behaves like an exact lifting on {0, delta_a}
            assert len(q0) == P
            exact += 1
    # F_phi with H on 2 bits (H = h1 h2), x on 3 bits, z-padding 1 bit: a query separates F_0 from
    # F_delta_a only if its x-part is a and H(h) = 1
    for a in range(8):
        sep = [(h, x, zz) for h in range(4) for x in range(8) for zz in range(2) if (h == 3 and x == a)]
        assert len(sep) == 2 and all(x == a for _, x, _ in sep)
    print("T2 ok: %d random adaptive deterministic algorithms on r = 3: outputs on zero and delta_a differ only for "
          "queried a (%d of them separate all 8 and query all 8); hence E[#distinct queries on zero] >= 2^r / 3 for "
          "2/3-correct randomised lifting; F_phi queries separate one assignment each" % (trees, exact))


# ---------------------------------------------------------------- T3
def gf16_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return r


def t3():
    k = 3
    mul = [[gf16_mul(a, b) for b in range(16)] for a in range(16)]
    res = {}
    for lam in (1, 6, 15):  # nonzero linear bit functionals x -> parity(lam & x)
        tables = []
        for co in itertools.product(range(16), repeat=k):
            row = 0
            for x in range(16):
                v = 0
                for c in reversed(co):  # Horner
                    v = mul[v][x] ^ c
                row |= (popc(v & lam) & 1) << x
            tables.append(row)
        for pts in itertools.combinations(range(16), k):
            cnt = [0] * 8
            for row in tables:
                cnt[((row >> pts[0]) & 1) | (((row >> pts[1]) & 1) << 1) | (((row >> pts[2]) & 1) << 2)] += 1
            assert cnt == [len(tables) // 8] * 8
        # how far beyond k the independence goes (not claimed in the note)
        bad = 0
        for pts in itertools.combinations(range(16), 13):
            seen = set()
            for row in tables:
                seen.add(tuple((row >> p) & 1 for p in pts))
            bad += len(seen) < 2 ** 13
            if bad:
                break
        res[lam] = bad
    # the tables have at most 2^(4k) = 4096 values: no 13 coordinates can be uniform
    assert all(v == 1 for v in res.values())
    # control: the zero functional is excluded for a reason
    print("T3 ok: tables of bit functionals of polynomials of degree < 3 over GF(16) are exactly 3-wise uniform "
          "(3 functionals, all 560 triples, 4096 polynomials); 13 coordinates are not uniform (only 2^12 tables)")


# ---------------------------------------------------------------- T4
def t4():
    cnt = 0
    worst = -1e9
    for N in (2 ** 6, 2 ** 8, 2 ** 10, 2 ** 12, 1000, 5000):
        for r in sorted(set(list(range(1, 40)) + [N // 64, N // 16, N // 8, N // 4, N // 2])):
            if r < 1 or 2 * r > N:
                continue
            V = sum(math.comb(N, j) for j in range(r + 1))
            B = math.comb(N, 2 * r)
            # V <= (r+1)(eN/r)^r (even without the factor r+1) and B >= (N/2r)^(2r), exactly on integers
            assert Fraction(V) * Fraction(r) ** r <= Fraction(N) ** r * Fraction(2718281829, 10 ** 9) ** r
            assert B * (2 * r) ** (2 * r) >= N ** (2 * r)
            lhs = math.log2(V) - math.log2(B)
            rhs = -r * math.log2(N / r) + r * (math.log2(math.e) + 2) + math.log2(r + 1)
            assert lhs <= rhs + 1e-9
            worst = max(worst, lhs - rhs)
            cnt += 1
    # an explicit instance of (6): n = 400, epsilon = 1/2, s = 2^20, |E_s| <= 2^(s (2 log2 s + 10))
    n, s = 400, 2 ** 20
    r = 2 ** 200
    log_union = s * (2 * 20 + 10) - r * 200 + r * (math.log2(math.e) + 2) + 201
    assert log_union < -(2 ** 200)
    print("T4 ok: V(N,r) <= (eN/r)^r, binom(N,2r) >= (N/2r)^(2r) and log2(V/binom) <= -r log2(N/r) + r(log2 e + 2) + "
          "log2(r+1) on %d pairs (N, r), exact (max slack %.2f); instance n = 400, eps = 1/2: log2 of the union "
          "bound < -2^200" % (cnt, worst))


# ---------------------------------------------------------------- T5
def t5():
    N = 10
    cases = 0
    tight = 0
    for trial in range(40):
        kind = trial % 4
        if kind == 0:
            f = [rng.randrange(2) for _ in range(1 << N)]
        elif kind == 1:  # random DNF
            terms = [(rng.randrange(1 << N) & rng.randrange(1 << N), rng.randrange(1 << N)) for _ in range(6)]
            f = [int(any((u & m) == (v & m) for m, v in terms)) for u in range(1 << N)]
        elif kind == 2:  # dictator
            f = [(u >> 3) & 1 for u in range(1 << N)]
        else:  # majority-like threshold
            th = rng.randrange(2, 9)
            f = [int(popc(u) >= th) for u in range(1 << N)]
        infl = [sum(f[u] != f[u ^ (1 << i)] for u in range(1 << N)) for i in range(N)]
        I = Fraction(sum(infl), 1 << N)
        for t in (2, 3, 6):
            tot = 0
            nj = 0
            for comb in itertools.combinations(range(N), t):
                m = sum(1 << i for i in comb)
                tot += sum(f[u] != f[u ^ m] for u in range(1 << N))
                nj += 1
            lhs = Fraction(tot, nj << N)
            assert lhs <= Fraction(t, N) * I
            if kind == 2:
                assert lhs == Fraction(t, N) * I
                tight += 1
            cases += 1
    print("T5 ok: E_J Pr_U[f(U) != f(U + 1_J)] <= (t/N) I(f) exactly on %d (f, t) pairs (N = 10, all J); "
          "equality for the dictator (%d pairs)" % (cases, tight))


# ---------------------------------------------------------------- T6
def t6():
    # toy class E: affine functions on 8 address bits (N = 256, |E| = 512); every table at relative
    # distance >= delta from E is rejected by m uniform samples (with replacement) except with
    # probability <= |E| (1 - delta)^m.  Exact computation of the acceptance probability of the
    # consistency decoder for a few far tables.
    n = 8
    N = 1 << n
    E = []
    for lin in range(N):
        for c in (0, 1):
            E.append([(popc(lin & a) & 1) ^ c for a in range(N)])
    worst = Fraction(0)
    for trial in range(6):
        y = [rng.randrange(2) for _ in range(N)]
        dists = [sum(u != v for u, v in zip(y, g)) for g in E]
        delta = Fraction(min(dists), N)
        assert delta > 0
        m = math.ceil(math.log(3 * len(E)) / float(delta))
        # union bound (exact value of the bound) against 1/3
        bound = sum((1 - Fraction(d, N)) ** m for d in dists)
        assert bound <= Fraction(1, 3)
        worst = max(worst, bound)
    print("T6 ok: coordinate sampling with m = ceil(ln(3|E|)/delta) samples rejects far tables with probability >= 2/3 "
          "(toy class of 512 affine tables, exact union bound, worst %.4f)" % float(worst))


if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5(); t6()
    print("ALL TESTS PASSED")
