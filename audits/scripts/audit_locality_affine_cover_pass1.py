#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_LOCALITY_AFFINE_COVER_CHATGPT.md
(ChatGPT round 32).  Standard library only.  Run: python3 audits/scripts/audit_locality_affine_cover_pass1.py

T1  Section 3: collision probability of a random linear map (exhaustive, small case),
    the staged hash construction on random address sets (correct on D, stage sizes).
T2  Section 3: number of functions computable with <= s gates over B2 against 2^D(s).
T3  Section 3 (A), (B), (C) on a toy promise (m = 3, exact YES / NO sets).
T4  Section 4: exact pass probability 1/2 per check, and the circuit H on a random cover.
T5  Section 5: trace-polynomial code over GF(16), GF(32): linearity, k-wise independence,
    kernel, coset and the perfect parity distinguisher.
T6  Parameters: the sum over stages, q_minus, D(s).
"""
import itertools, math, random
from fractions import Fraction

random.seed(20261215)
par = lambda x: bin(x).count("1") & 1


def rank(rows):
    rows = list(rows); r = 0
    piv = []
    for v in rows:
        for p in piv:
            v = min(v, v ^ p)
        if v:
            piv.append(v); r += 1
    return r


# ---------------------------------------------------------------- T1
def T1():
    # exhaustive: m = 3, ell = 2: every pair x != y collides for exactly 1/4 of the maps
    m, ell = 3, 2
    maps = list(itertools.product(range(1 << m), repeat=ell))  # rows of the matrix
    h = lambda rows, x: tuple(par(r & x) for r in rows)
    for x in range(1 << m):
        for y in range(x):
            c = sum(h(rows, x) == h(rows, y) for rows in maps)
            assert Fraction(c, len(maps)) == Fraction(1, 4)
    print("T1a exhaustive collision probability 2^-ell (m=3, ell=2): OK")

    def build(D, lab, m):
        """returns the list of stages (rows, valid dict bucket->label), and the rest dict"""
        stages = []; cur = list(D); tries_all = []
        while len(cur) >= 2:
            q = len(cur); ell = math.ceil(math.log2(q)) + 2
            tries = 0
            while True:
                tries += 1
                rows = [random.getrandbits(m) for _ in range(ell)]
                bucket = {}
                for x in cur:
                    bucket.setdefault(tuple(par(r & x) for r in rows), []).append(x)
                noniso = sum(len(b) for b in bucket.values() if len(b) > 1)
                # number of nonisolated addresses <= number of ordered colliding pairs
                assert noniso <= sum(len(b) * (len(b) - 1) for b in bucket.values())
                if 4 * noniso <= q:
                    break
            tries_all.append(tries)
            table = {k: lab[b[0]] for k, b in bucket.items() if len(b) == 1}
            stages.append((rows, table, ell, q))
            cur = [x for b in bucket.values() if len(b) > 1 for x in b]
        rest = {x: lab[x] for x in cur}
        return stages, rest, tries_all

    def evaluate(stages, rest, x):
        for rows, table, ell, q in stages:
            k = tuple(par(r & x) for r in rows)
            if k in table:          # validity bit
                return table[k]
        return rest.get(x, 0)

    for m, q in [(12, 40), (16, 500), (20, 3000), (24, 20000)]:
        D = random.sample(range(1 << m), q)
        lab = {x: random.getrandbits(1) for x in D}
        stages, rest, tries = build(D, lab, m)
        assert all(evaluate(stages, rest, x) == lab[x] for x in D)
        qs = [s[3] for s in stages]
        assert all(4 * qs[i + 1] <= qs[i] for i in range(len(qs) - 1))
        tab = sum(2 * 2 ** s[2] / s[2] for s in stages)      # two lookup tables, Lupanov order
        hashc = sum(m * s[2] for s in stages)
        print("T1b m=%d q=%d stages=%d sizes=%s max tries=%d  sum 2*2^ell/ell=%.0f  (q/log2(q+2)=%.0f, ratio %.1f)  hash m*ell sum=%d (m log^2 q=%.0f)"
              % (m, q, len(stages), qs, max(tries), tab, q / math.log2(q + 2), tab / (q / math.log2(q + 2)), hashc, m * math.log2(q) ** 2))
    # mean of nonisolated against the bound q(q-1)2^-ell
    m, q = 16, 300; ell = math.ceil(math.log2(q)) + 2
    D = random.sample(range(1 << m), q); tot = 0; R = 400
    for _ in range(R):
        rows = [random.getrandbits(m) for _ in range(ell)]
        cnt = {}
        for x in D:
            k = tuple(par(r & x) for r in rows); cnt[k] = cnt.get(k, 0) + 1
        tot += sum(c for c in cnt.values() if c > 1)
    print("T1c mean nonisolated %.2f <= q(q-1)2^-ell = %.2f <= q/4 = %.1f" % (tot / R, q * (q - 1) / 2 ** ell, q / 4))
    assert tot / R <= q * (q - 1) / 2 ** ell


# ---------------------------------------------------------------- T2
def funcs_upto(m, smax):
    """set of truth tables (ints on 2^m bits) computable with <= s gates, s = 0..smax (B2, constants allowed)"""
    N = 1 << m; full = (1 << N) - 1
    inputs = []
    for i in range(m):
        t = 0
        for x in range(N):
            if x >> i & 1:
                t |= 1 << x
        inputs.append(t)
    base = frozenset(inputs + [0, full])

    def gate(g, a, b):
        r = 0
        if g & 1: r |= ~a & ~b
        if g & 2: r |= ~a & b
        if g & 4: r |= a & ~b
        if g & 8: r |= a & b
        return r & full
    res = [set(base)]
    states = {base}
    for s in range(1, smax + 1):
        new = set()
        for st in states:
            l = sorted(st)
            for a in l:
                for b in l:
                    for g in range(16):
                        f = gate(g, a, b)
                        if f not in st:
                            new.add(st | {f})
        states = new
        fs = set(res[-1])
        for st in states:
            fs |= st
        res.append(fs)
    return res


def Dbound(m, s):
    if s <= 64:
        v = (s + 1) * (m + s + 2) * (16 * (m + s + 2) ** 2) ** s      # exact
        return (v - 1).bit_length()
    return math.ceil(math.log2(s + 1) + math.log2(m + s + 2) + s * (4 + 2 * math.log2(m + s + 2)))


def T2():
    for m, smax in [(2, 3), (3, 2)]:
        res = funcs_upto(m, smax)
        for s, fs in enumerate(res):
            assert len(fs) <= 2 ** Dbound(m, s)
            print("T2 m=%d s=%d: %d functions computable (any wire as output), bound 2^D(s) = 2^%d" % (m, s, len(fs), Dbound(m, s)))
    return funcs_upto(3, 2)


# ---------------------------------------------------------------- T3
def T3(res3):
    m, N = 3, 8
    for s1, s2 in [(1, 2), (2, 3)]:
        YES = res3[s1]                       # size <= s1
        nonNO = res3[s2 - 1]                 # size <= s2 - 1; NO = size >= s2
        NO = set(range(256)) - nonNO
        assert not (YES & NO)
        # largest q such that every pattern on every q coordinates extends to YES
        qA = 0
        for q in range(1, N + 1):
            ok = True
            for T in itertools.combinations(range(N), q):
                mask = sum(1 << i for i in T)
                if len({f & mask for f in YES}) < 2 ** q:
                    ok = False; break
            if not ok:
                break
            qA = q
        # largest q such that every pattern on every q coordinates extends to NO
        qB = 0
        for q in range(1, N + 1):
            ok = all(len({f & sum(1 << i for i in T) for f in NO}) == 2 ** q for T in itertools.combinations(range(N), q))
            if not ok:
                break
            qB = q
        # (B): N - q > log2(#nonNO) is sufficient
        qsuff = max(q for q in range(N + 1) if 2 ** (N - q) > len(nonNO))
        assert qB >= qsuff
        # (C): acceptance probability of the projection oracle
        worst = Fraction(0)
        for q in range(1, N + 1):
            for T in itertools.combinations(range(N), q):
                mask = sum(1 << i for i in T)
                acc = {f & mask for f in YES}
                pU = Fraction(len(acc), 2 ** q)
                assert pU <= Fraction(len(YES), 2 ** q)
                pNO = Fraction(sum((f & mask) in acc for f in NO), len(NO))
                bound = Fraction(len(YES), 2 ** q) / Fraction(len(NO), 256)
                assert pNO <= bound
                # below the surjectivity scale the oracle accepts everything
                if q <= qA:
                    assert pNO == 1
        print("T3 m=3 s1=%d s2=%d: |YES|=%d |NO|=%d; all patterns on q <= %d coordinates extend to YES; on q <= %d to NO (sufficient condition gives %d); (C) bounds hold for all T"
              % (s1, s2, len(YES), len(NO), qA, qB, qsuff))
        # decision-tree consequence: an accepting certificate (set of fixed coordinates forcing 'not NO')
        minacc = min(q for q in range(N + 1) for T in itertools.combinations(range(N), q)
                     if any(all((g & sum(1 << i for i in T)) != (f & sum(1 << i for i in T)) for g in NO) for f in YES))
        assert minacc > qB
        print("   smallest set of coordinates of a YES table with no NO completion: %d > %d" % (minacc, qB))


# ---------------------------------------------------------------- T4
def T4():
    N = 10
    for trial in range(6):
        K = random.choice([1, 2, 3, 4])
        spaces = []
        for j in range(K):
            d = random.randint(2, 5)
            while True:
                basis = [random.getrandbits(N) for _ in range(d)]
                if rank(basis) == d:
                    break
            a = random.getrandbits(N)
            V = {0}
            for b in basis:
                V |= {v ^ b for v in V}
            perp = [w for w in range(1 << N) if all(par(w & b) == 0 for b in basis)]
            assert len(perp) == 2 ** (N - d)
            A = {a ^ v for v in V}
            # exact: for x outside A, exactly half of perp vanish on x - a; inside, all
            for x in range(1 << N):
                c = sum(par(w & (x ^ a)) == 0 for w in perp)
                assert c == (len(perp) if x in A else len(perp) // 2)
            spaces.append((a, A, perp))
        union = set().union(*[s[1] for s in spaces])
        NO = [x for x in range(1 << N) if x not in union]
        # an adversarial Q: uniform on a random small subset of NO
        Qs = random.sample(NO, 40)
        delta = Fraction(1, 4)
        L = math.ceil(math.log2(K / delta))
        # average over the checks of E_Q H, exact per point: 1 - prod_j (1 - 2^-L)  <= K 2^-L
        exact = 1 - (1 - Fraction(1, 2 ** L)) ** K
        assert exact <= Fraction(K, 2 ** L) <= delta
        best = None
        for rep in range(200):
            checks = [[random.choice(p) for _ in range(L)] for (a, A, p) in spaces]
            H = lambda x: any(all(par(w & (x ^ a)) == 0 for w in ch) for (a, A, p), ch in zip(spaces, checks))
            assert all(H(x) for x in union)          # every selection accepts the union
            e = Fraction(sum(H(x) for x in Qs), len(Qs))
            best = e if best is None else min(best, e)
            if e <= delta:
                break
        assert best <= delta
        print("T4 trial %d: N=%d K=%d L=%d, half-probability exact on all points; selection with E_Q H = %s <= delta = %s found after %d draws; H = 1 on the union (%d points)"
              % (trial, N, K, L, best, delta, rep + 1, len(union)))
    # K = 1: one parity rejects at least half of Q for some w (averaging); here exact minimum
    print("T4 K=1 remark: mean over w of Q-acceptance is exactly 1/2 (shown above pointwise)")


# ---------------------------------------------------------------- T5
def gf(m, poly):
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a >> m & 1: a ^= poly
            b >>= 1
        return r
    return mul


def T5():
    for m, poly, ks in [(4, 0b10011, [1, 2, 3, 4]), (5, 0b100101, [2, 3, 4])]:
        mul = gf(m, poly); N = 1 << m
        def tr(x):
            t = 0; y = x
            for _ in range(m):
                t ^= y; y = mul(y, y)
            assert t in (0, 1)
            return t
        pw = [[1] * N]
        for j in range(1, max(ks)):
            pw.append([mul(pw[-1][x], x) for x in range(N)])
        for k in ks:
            # generators: tables of Tr(e x^j), e in a basis of F over F_2
            gens = []
            for j in range(k):
                for i in range(m):
                    e = 1 << i
                    gens.append(sum(tr(mul(e, pw[j][x])) << x for x in range(N)))
            d = rank(gens)
            # k-wise independence of the uniform distribution on V <=> every k coordinates are
            # linearly independent functionals on V <=> restriction of V to any k coordinates is onto
            ok = True
            for S in itertools.combinations(range(N), k):
                mask = sum(1 << i for i in S)
                if rank([g & mask for g in gens]) < k:
                    ok = False; break
            assert ok
            # (k+1)-wise fails when k < N (so "k-wise" is the exact order in these cases) -- informational
            fail = None
            if k + 1 <= N:
                for S in itertools.combinations(range(N), k + 1):
                    mask = sum(1 << i for i in S)
                    if rank([g & mask for g in gens]) < k + 1:
                        fail = S; break
            # coset and parity distinguisher
            piv = []
            for g in gens:
                for p in piv: g = min(g, g ^ p)
                if g: piv.append(g)
            def inV(x):
                for p in piv: x = min(x, x ^ p)
                return x == 0
            msg = ""
            if d < N:
                while True:
                    b = random.getrandbits(N)
                    if not inV(b): break
                # w in V^perp with <w,b> = 1: solve by search over random combinations of a perp basis
                # perp basis by elimination on the N x N system
                perp = []
                # brute force is 2^N; N <= 32: use linear algebra instead
                rows = piv[:]
                # reduced echelon
                rows.sort(reverse=True)
                for i in range(len(rows)):
                    hb = rows[i].bit_length() - 1
                    for j2 in range(len(rows)):
                        if j2 != i and rows[j2] >> hb & 1: rows[j2] ^= rows[i]
                heads = {r.bit_length() - 1: r for r in rows}
                free = [c for c in range(N) if c not in heads]
                for c in free:
                    w = 1 << c
                    for hb, r in heads.items():
                        if r >> c & 1: w |= 1 << hb
                    assert all(par(w & g) == 0 for g in gens)
                    perp.append(w)
                assert len(perp) == N - d
                w = next(w for w in perp if par(w & b))     # exists because b is not in V = (V^perp)^perp
                # perfect distinguisher on samples of V and V + b
                for _ in range(300):
                    v = 0
                    for g in gens:
                        if random.getrandbits(1): v ^= g
                    assert par(w & v) == 0 and par(w & (v ^ b)) == 1
                msg = "parity w separates V from V+b on 300 samples"
            print("T5 GF(2^%d) k=%d: dim V = %d (k m = %d, kernel dim %d); every %d coordinates independent: OK; %s; %s"
                  % (m, k, d, k * m, k * m - d, k, "some %d coordinates dependent" % (k + 1) if fail else "no dependent (k+1)-set", msg))
    # direct distribution check, GF(16), k = 3: joint law of 3 coordinates over all 16^3 coefficient vectors
    m, poly = 4, 0b10011; mul = gf(m, poly); N = 16
    def tr(x):
        t = 0; y = x
        for _ in range(m):
            t ^= y; y = mul(y, y)
        return t
    tabs = []
    for a0 in range(N):
        for a1 in range(N):
            for a2 in range(N):
                tabs.append(sum(tr(a0 ^ mul(a1, x) ^ mul(a2, mul(x, x))) << x for x in range(N)))
    for S in itertools.combinations(range(N), 3):
        cnt = {}
        for t in tabs:
            key = tuple(t >> i & 1 for i in S); cnt[key] = cnt.get(key, 0) + 1
        assert len(cnt) == 8 and set(cnt.values()) == {len(tabs) // 8}
    print("T5 direct: GF(16), k=3, all 4096 coefficient vectors: every 3 coordinates exactly uniform (560 triples); distinct tables: %d" % len(set(tabs)))


# ---------------------------------------------------------------- T6
def T6():
    # stage sum: q_j = q/4^j; sum of 2^ell_j/ell_j against q/log2(q+2)
    for e in [10, 20, 40, 80]:
        q = 2 ** e; tot = Fraction(0); qj = q
        while qj >= 2:
            ell = math.ceil(math.log2(qj)) + 2
            tot += Fraction(2 * 2 ** ell, ell); qj //= 4
        print("T6a q=2^%d: sum_j 2*2^ell_j/ell_j divided by q/log2(q+2) = %.2f" % (e, float(tot / Fraction(q)) * math.log2(q + 2)))
    # q_minus and D(s1): both of order s1 log s1; D(s2) = o(N)
    C = 1
    for beta in [0.5, 0.25]:
        for m in [40, 80, 160, 320]:
            N = 2 ** m
            s1 = int(2 ** (beta * m)) // (C * m); s2 = int(2 ** (beta * m))
            D1 = Dbound(m, s1); D2 = Dbound(m, s2)
            print("T6b beta=%.2f m=%d: s1 log2 s1 = 2^%.1f, D(s1) = 2^%.1f (ratio D(s1)/(s1 log2 s1) = %.2f), N^beta = 2^%.1f, D(s2)/N = 2^%.1f, m^3/s1 = %.2g"
                  % (beta, m, math.log2(s1 * math.log2(s1)), math.log2(D1), D1 / (s1 * math.log2(s1)), beta * m, math.log2(D2) - m, m ** 3 / s1))


if __name__ == "__main__":
    T1(); res3 = T2(); T3(res3); T4(); T5(); T6()
    print("ALL TESTS PASSED")
