#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND_CHATGPT.md (ChatGPT round 57).
Standard library only. Run: python3 <this file>   (about 30 s)."""
import random, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict

rnd = random.Random(57)
def wt(x): return bin(x).count("1")

# ---------- T1: Theorem A ----------
def A_v(v, j, nb):
    """the map x -> (x_i + v_i x_j)_{i != j} on nb = n+1 bits, as a list"""
    out = []
    for x in range(1 << nb):
        y = x ^ v if x >> j & 1 else x            # y_i = x_i + v_i x_j, and y_j = 0
        lowmask = (1 << j) - 1
        out.append((y & lowmask) | (y >> (j + 1) << j))
    return out

def T1():
    n_cases = 0; swaps = 0
    for n in (2, 3, 4):
        nb = n + 1; D = 1 << nb
        qmax = max(q for q in range(1, D) if q * (q - 1) // 2 < D - 1 and q + 2 < D)
        lists = itertools.combinations(range(D), qmax) if n == 2 else (tuple(rnd.sample(range(D), qmax)) for _ in range(60))
        for Q in lists:
            diffs = {x ^ y for x, y in itertools.combinations(Q, 2)}
            v = next(v for v in range(1, D) if v not in diffs)       # exists by counting
            j = next(i for i in range(nb) if v >> i & 1)
            f = A_v(v, j, nb)
            assert sorted(Counter(f).values()) == [2] * (D // 2) and all(f[x] == f[x ^ v] for x in range(D))
            assert len({f[x] for x in Q}) == len(Q)                  # injective on Q
            # every genuine collision the decoder could output is {a, a+v}; defeat each of them
            for a0 in range(D):
                b0 = a0 ^ v
                if a0 > b0: continue
                assert not (a0 in Q and b0 in Q)
                a, b = (a0, b0) if a0 not in Q else (b0, a0)
                c = next(c for c in range(D) if c not in Q and c not in (a, b))
                assert f[c] != f[a]
                g = f[:]; g[a], g[c] = f[c], f[a]
                assert sorted(Counter(g).values()) == [2] * (D // 2)   # exactly two-to-one
                assert all(g[x] == f[x] for x in Q) and g[a] != g[b]
                swaps += 1
            n_cases += 1
    # threshold: q(q-1)/2 < D-1 holds for q < 2^(n/2); and the remark on the purely linear family
    for n in range(2, 60):
        q = int(2 ** (n / 2)); assert q * (q - 1) // 2 < 2 ** (n + 1) - 1
    print("T1 Theorem A: for %d query lists (all lists of maximal admissible size for n = 2, random for n = 3, 4) a vector v outside the difference set exists, A_v is linear, exactly two-to-one with kernel {0,v} and injective on Q, and for each of its %d collisions the swapped map g is exactly two-to-one, agrees with A_v on Q and separates the pair" % (n_cases, swaps))

# ---------- T2: negative control (two-batch algorithm on affine maps with <= 2 corrupted values) ----------
def T2():
    nb = 15; n = 14; D = 1 << nb; ok = 0
    centers = [0b111 << (3 * i) for i in range(5)]
    assert all(wt(a ^ b) >= 3 for a, b in itertools.combinations(centers, 2))
    def rank_and_kernel(colvals):
        # columns colvals[i] = L(e_i) in F_2^n; returns a nonzero kernel vector of x -> xor of columns
        basis = {}                                   # pivot -> (value, combination)
        for i, c in enumerate(colvals):
            comb = 1 << i
            while c:
                pv = c.bit_length() - 1
                if pv not in basis: basis[pv] = (c, comb); break
                c ^= basis[pv][0]; comb ^= basis[pv][1]
            else: return comb
        return None
    for trial in range(40):
        while True:
            cols = [rnd.randrange(1 << n) for _ in range(nb)]
            const = rnd.randrange(1 << n)
            kv = rank_and_kernel(cols)
            # rank n iff the kernel is one-dimensional: check that removing one coordinate of kv gives full rank
            if kv is not None:
                jj = kv.bit_length() - 1
                if rank_and_kernel(cols[:jj] + cols[jj + 1:]) is None: break
        def aff(x):
            y = const
            while x:
                i = (x & -x).bit_length() - 1; y ^= cols[i]; x &= x - 1
            return y
        mode = trial % 4; corrupt = {}
        if mode == 0:      # two corruptions inside the stars
            for cpt in rnd.sample(centers, 2): corrupt[cpt ^ (1 << rnd.randrange(nb))] = rnd.randrange(1 << n)
        elif mode == 1:    # the swap family of Theorem A
            a, c = rnd.sample(range(D), 2); corrupt[a] = aff(c); corrupt[c] = aff(a)
        elif mode == 2:    # corrupt the pairs the second batch will ask (adversary knows v)
            corrupt[0] = aff(0) ^ 1; corrupt[1 if kv != 1 else 2] = rnd.randrange(1 << n)
        else:
            for a in rnd.sample(range(D), 2): corrupt[a] = rnd.randrange(1 << n)
        g = lambda x: corrupt.get(x, aff(x))
        # batch 1: five stars
        ans = {x: g(x) for cpt in centers for x in [cpt] + [cpt ^ (1 << i) for i in range(nb)]}
        assert len(ans) == 5 * (nb + 1)
        descs = []
        for cpt in centers:
            cl = tuple(ans[cpt] ^ ans[cpt ^ (1 << i)] for i in range(nb))
            c0 = ans[cpt]
            for i in range(nb):
                if cpt >> i & 1: c0 ^= cl[i]
            descs.append((cl, c0))
        (cl, c0), cnt = Counter(descs).most_common(1)[0]
        assert cnt >= 3 and list(cl) == cols and c0 == const
        v = rank_and_kernel(list(cl))
        pairs = []; used = set(); x = 0
        while len(pairs) < 3:
            if x not in used and x ^ v not in used: pairs.append((x, x ^ v)); used |= {x, x ^ v}
            x += 1
        hit = [(a, b) for a, b in pairs if g(a) == g(b)]
        assert hit and hit[0][0] != hit[0][1]; ok += 1
    print("T2 negative control (n+1 = 15): five disjoint stars, majority reconstruction, three disjoint pairs {a, a+v}: a verified collision is output in %d/%d runs (corruptions inside stars, the swap family, corruptions aimed at the second batch, random)" % (ok, 40))

# ---------- T3: Lemma C and the hitting-list step of Theorem D ----------
def matching(f):
    fib = defaultdict(list)
    for x, y in enumerate(f): fib[y].append(x)
    return [(l[i], l[i + 1]) for l in fib.values() for i in range(0, len(l) - 1, 2)]

def T3():
    n1 = 0; worst = 0.0
    for _ in range(300):
        nb = rnd.randint(3, 8); D = 1 << nb; R = D // 2
        mode = rnd.random()
        f = [rnd.randrange(R) for _ in range(D)] if mode < 0.5 else ([rnd.randrange(max(1, R // 8)) for _ in range(D)] if mode < 0.7 else [x >> 1 for x in range(D)])
        M = matching(f); assert 4 * len(M) >= D
        ch = rnd.randint(0, D // 4); g = f[:]
        # adversarial changes: one endpoint of distinct matching pairs first
        tgt = [p[0] for p in rnd.sample(M, min(ch, len(M)))]
        for x in tgt: g[x] = (f[x] + 1 + rnd.randrange(R - 1)) % R if R > 1 else f[x]
        dis = sum(a != b for a, b in zip(f, g))
        bad = sum(g[a] != g[b] for a, b in M)
        assert Fr(bad, len(M)) <= Fr(4 * dis, D)
        worst = max(worst, (bad / len(M)) / (4 * dis / D) if dis else 0); n1 += 1
    # Theorem D, toy version: D = 64, R = 32, delta = 1/16 (fewer than 4 disagreements)
    D, R, delta = 64, 32, Fr(1, 16); n2 = 0; tmax = 0
    for _ in range(20):
        fam = []
        for c in range(6):
            base = [rnd.randrange(R) for _ in range(D)]; fam.append(base)
            for _ in range(40):
                gph = base[:]; x = rnd.randrange(D); gph[x] = rnd.randrange(R); fam.append(gph)
        dist = lambda a, b: sum(u != v for u, v in zip(a, b))
        # first batch: random addresses until every pair at distance >= delta D is separated
        Q = []
        far = [(i, j) for i in range(len(fam)) for j in range(i) if dist(fam[i], fam[j]) >= delta * D]
        while far:
            x = rnd.randrange(D); Q.append(x); far = [(i, j) for i, j in far if fam[i][x] == fam[j][x]]
        truth = rnd.choice(fam); z = tuple(truth[x] for x in Q)
        V = [g for g in fam if tuple(g[x] for x in Q) == z]
        assert all(dist(a, b) < delta * D for a in V for b in V)
        C0 = V[0]; M = matching(C0)
        assert all(Fr(sum(C[a] == C[b] for a, b in M), len(M)) >= 1 - 4 * delta for C in V)
        W = []; t = 0
        while not all(any(C[a] == C[b] for a, b in W) for C in V):
            W.append(rnd.choice(M)); t += 1
        assert any(truth[a] == truth[b] and a != b for a, b in W); tmax = max(tmax, t); n2 += 1
    print("T3 Lemma C: matching of size >= D/4 and destroyed fraction <= 4 * (disagreement fraction) in %d cases (max ratio %.3f, adversarial changes); Theorem D toy version (D = 64, delta = 1/16, 246 maps): consistent maps pairwise closer than delta, each collides on >= 3/4 of M_C0, a simultaneous list W found with at most %d sampled pairs and contains a collision of the hidden map: %d runs" % (n1, worst, tmax, n2))

# ---------- T4: Theorem E sufficient condition (greedy packing) ----------
def T4():
    n = 0
    for _ in range(200):
        D = 64; r = rnd.randint(1, 4); nw = rnd.randint(5, 200)
        traces = [frozenset(rnd.sample(range(D), rnd.randint(1, r))) for _ in range(nw)]
        # largest alpha D such that every deletion set of that size is avoided by some trace is hard to compute;
        # instead run the greedy packing and check its guarantee: stop when no trace avoids the union
        union = set(); packed = []
        while True:
            cand = [t for t in traces if not t & union]
            if not cand: break
            packed.append(cand[0]); union |= cand[0]
        # the union is a deletion set avoided by no trace, so alpha D < |union|; the packed traces number
        # >= |union|/r > alpha D / r and are disjoint: uniform choice has marginals <= 1/len(packed)
        assert len(packed) * r >= len(union)
        marg = Counter(x for t in packed for x in t)
        assert max(marg.values()) == 1; n += 1
    print("T4 greedy packing of disjoint traces: number of packed traces >= |union|/r and every address lies in at most one of them: %d random trace systems" % n)

# ---------- T5: Section 5 ----------
def T5():
    # (a) truncated random permutation: m exposed distinct points, any (adaptive) strategy
    N = 16; m = 4
    partner = lambda y: y ^ 1                       # outputs that agree after deleting one bit
    def prob(strategy):
        # exact probability over lazy sampling that two exposed answers are partners
        tot = Fr(0)
        def rec(hist, pr):
            nonlocal tot
            xs = [h[0] for h in hist]; ys = [h[1] for h in hist]
            if any(partner(y) in ys for y in ys): tot += pr; return
            if len(hist) == m: return
            x = strategy(tuple(hist), xs)
            for y in range(N):
                if y not in ys: rec(hist + [(x, y)], pr / (N - len(ys)))
        rec([], Fr(1)); return tot
    vals = set()
    for s in range(4):
        table = {}
        def strat(hist, xs, table=table):
            if hist not in table: table[hist] = rnd.choice([x for x in range(N) if x not in xs])
            return table[hist]
        vals.add(prob(strat))
    assert len(vals) == 1
    pv = vals.pop(); bound = Fr(m * (m - 1) // 2, N - 1); seq = sum(Fr(j, N - j) for j in range(m))
    assert pv <= bound <= seq
    # (b) inequalities (2), (3): exact, for a posterior on seed functions all within distance < delta of a reference
    res = []
    for trial in range(30):
        D = 64; R = 32; dchg = rnd.randint(1, 6)
        h = [rnd.randrange(R) for _ in range(D)] if trial % 3 else [rnd.randrange(3) for _ in range(D)]
        seeds = []
        for _ in range(rnd.randint(2, 25)):
            f = h[:]
            for x in rnd.sample(range(D), rnd.randint(0, dchg)): f[x] = rnd.randrange(R)
            seeds.append(f)
        wts = [Fr(rnd.randint(1, 9)) for _ in seeds]; W = sum(wts); wts = [w / W for w in wts]
        delta = max(Fr(sum(a != b for a, b in zip(f, h)), D) for f in seeds)
        # law of X1 given Y = y:  m_y(x1) proportional to sum_r w_r [f_r(x1) = y]
        my = defaultdict(lambda: defaultdict(Fr))
        for f, w in zip(seeds, wts):
            for x1 in range(D): my[f[x1]][x1] += w / D
        py = {y: sum(dd.values()) for y, dd in my.items()}
        p2 = p3 = Fr(0)
        for f, w in zip(seeds, wts):
            for x in range(D):
                y = f[x]; dd = my[y]
                p2 += w / D * sum(pr for x1, pr in dd.items() if f[x1] != y) / py[y]
                p3 += w / D * dd[x] / py[y]
        assert p2 <= 4 * delta and p3 <= Fr(R, D)
        res.append((float(p2 / delta) if delta else 0.0, float(p3)))
    print("T5 (a) truncated random permutation on 16 points, 4 exposed points: partner-collision probability %s is the same for every adaptive strategy tested, <= C(4,2)/15 = %s (naive sequential bound %s); (b) exact posterior experiment (D = 64, R = 32): Pr[f_R0(X1) != Y] <= 4 delta in 30 cases (max ratio to delta %.3f), Pr[X = X1] <= R/D (max %.4f)" % (pv, bound, seq, max(a for a, _ in res), max(b for _, b in res)))

T1(); T2(); T3(); T4(); T5()
print("ALL TESTS PASSED")
