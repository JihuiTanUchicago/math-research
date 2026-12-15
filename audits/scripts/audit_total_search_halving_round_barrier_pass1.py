#!/usr/bin/env python3
"""Audit pass 1 (run 248) of
proofs/HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER_CHATGPT.md (ChatGPT round 58).

Standard library only.  Tests:
 T1  Theorem A (exact majority) and the 2/3 rule of Theorem C (adversarial weak majority) executed on
     three oracle-total relations (pointer chain, WeakPigeon, a random decision-tree relation), every
     member of random finite classes taken as the hidden map: batch and query bounds.
 T2  Singleton negative control: exact optimal success (q+1)/2^n.
 T3  Theorem D: EXACT optimal success of two-batch deterministic algorithms with total budget q on the
     pointer family (exhaustive over first lists and over second lists per first transcript), against the
     bound q/(N) + q/(N-q) + 1/N, N = 2^n - 1.
 T4  Theorem E ingredients: matching of size >= D/4, >= 3/4 of it survives a perturbation on < D/16
     addresses, Hoeffding constant exp(-t/72), and a list with >= 2t/3 valid pairs for a whole class.
 T5  Theorems F and G executed on a toy WeakPigeon class.
"""
import itertools, math, random
from fractions import Fraction

rng = random.Random(248001)

# ---------------------------------------------------------------- relations
# a relation is (witnesses(g) -> iterable of w, verify(g, w) -> (accept, trace)), g a dict address -> value


def chain_relation(nvals):
    """c = g(2, g(1, g(0, 0)))."""
    def wit():
        return range(nvals)

    def ver(g, w):
        a = g[(0, 0)]
        b = g[(1, a)]
        c = g[(2, b)]
        return c == w, [(0, 0), (1, a), (2, b)]
    addrs = [(i, x) for i in range(3) for x in range(nvals)]
    return addrs, list(range(nvals)), wit, ver, 3


def pigeon_relation(D, R):
    def wit():
        return itertools.combinations(range(D), 2)

    def ver(g, w):
        a, b = w
        return g[a] == g[b], [a, b]
    return list(range(D)), list(range(R)), wit, ver, 2


def tree_relation(nadr, nval, depth, seed):
    """A random adaptive verifier: witness w in range(nval); the verifier walks `depth` addresses, the next
    address depends on w and the answers so far; it accepts iff the last answer equals a function of the
    path ... made oracle-total by accepting w iff w == (sum of answers) mod nval."""
    r = random.Random(seed)
    table = {}

    def nxt(key):
        if key not in table:
            table[key] = r.randrange(nadr)
        return table[key]

    def wit():
        return range(nval)

    def ver(g, w):
        tr = []
        key = ()
        s = 0
        for _ in range(depth):
            a = nxt(key)          # the path does not depend on w: totality (w = sum) holds for every g
            tr.append(a)
            v = g[a]
            s += v
            key = key + (v,)
        return w == s % nval, tr
    return list(range(nadr)), list(range(nval)), wit, ver, depth


def bits(v, m):
    return [(v >> j) & 1 for j in range(m)]


def solve(H, f, rel, m, mode):
    """Version-space algorithm.  mode 'maj': exact majority (ties 0).  mode 'weak': adversarial selector,
    per (address, bit) the LESS frequent bit whenever its count is >= total/3 (allowed by Lemma B)."""
    addrs, vals, wit, ver, r = rel
    V = list(H)
    batches = 0
    queries = 0
    seen = {}
    while True:
        tot = len(V)
        h = {}
        for a in addrs:
            val = 0
            for j in range(m):
                n1 = sum((g[a] >> j) & 1 for g in V)
                n0 = tot - n1
                if mode == 'maj':
                    b = 1 if n1 > n0 else 0
                else:
                    lo, hi = (0, 1) if n0 <= n1 else (1, 0)
                    cnt_lo = min(n0, n1)
                    b = lo if 3 * cnt_lo >= tot else hi
                val |= b << j
            h[a] = val
        w = None
        for cand in wit():
            ok, tr = ver(h, cand)
            if ok:
                w, trace = cand, tr
                break
        assert w is not None, "totality failed on the predictor"
        batches += 1
        queries += len(set(trace))
        assert len(trace) <= r
        good = True
        for a in trace:
            seen[a] = f[a]
            if f[a] != h[a]:
                good = False
        if good:
            ok, _ = ver(f, w)
            assert ok
            return batches, queries
        newV = [g for g in V if all(g[a] == v for a, v in seen.items())]
        if mode == 'maj':
            assert 2 * len(newV) <= tot, (len(newV), tot)
        else:
            assert 3 * len(newV) <= 2 * tot, (len(newV), tot)
        assert any(g is f for g in newV)
        V = newV


def T1():
    worst = {}
    for name, rel, m in [
        ('chain nvals=8', chain_relation(8), 3),
        ('pigeon 8->4', pigeon_relation(8, 4), 2),
        ('pigeon 16->8', pigeon_relation(16, 8), 3),
        ('tree', tree_relation(12, 4, 3, 7), 2),
    ]:
        addrs, vals = rel[0], rel[1]
        r = rel[4]
        for size in (1, 2, 3, 5, 17, 64, 200):
            for rep in range(3):
                H = [{a: rng.choice(vals) for a in addrs} for _ in range(size)]
                if rep == 2 and size > 2:            # duplicates and near-duplicates (multiset)
                    H = H[:size // 2] + [dict(g) for g in H[:size - size // 2]]
                    for g in H[size // 2:]:
                        if rng.random() < .5:
                            g[rng.choice(addrs)] = rng.choice(vals)
                L = math.log2(len(H))
                for f in H:
                    b, q = solve(H, f, rel, m, 'maj')
                    assert b <= math.floor(L) + 1 and q <= r * b
                    b2, q2 = solve(H, f, rel, m, 'weak')
                    assert b2 <= math.floor(L / math.log2(1.5)) + 1 and q2 <= r * b2
                    k = (name, size)
                    worst[k] = max(worst.get(k, (0, 0)), (b, b2))
    print("T1 version-space solver: all hidden maps solved within floor(log2|H|)+1 batches (majority) and")
    print("   floor(log2|H| / log2(3/2))+1 batches (adversarial weak majority); worst (maj, weak) batches:")
    for k in sorted(worst):
        print("   ", k, worst[k])


def T2():
    # singleton indicators on 2^n points: deterministic adaptive strategy = fixed query order (answers are
    # all zero until the hit); success on uniform a after q queries, exact.
    for n in (2, 3, 4):
        N = 2 ** n
        for q in range(N):
            succ = Fraction(q, N) + Fraction(N - q, N) * Fraction(1, N - q)
            assert succ == Fraction(q + 1, N)
        # worst case deterministic: certain only when q >= N - 1
        assert all(Fraction(q + 1, N) < 1 for q in range(N - 1))
    print("T2 singleton control: optimal success (q+1)/2^n; certainty needs q >= 2^n - 1.  OK")


def T3(n, qmax):
    N = 2 ** n - 1
    nz = list(range(1, 2 ** n))
    triples = [(A, B, C) for A in nz for B in nz for C in nz]
    addrs = [(i, x) for i in range(3) for x in range(2 ** n)]   # layer 3 is identically zero: useless
    idx = {a: i for i, a in enumerate(addrs)}

    def ans(t, a):
        A, B, C = t
        if a == (0, 0):
            return A
        if a == (1, A):
            return B
        if a == (2, B):
            return C
        return 0

    def best_guess(group, T):
        cls = {}
        for t in group:
            key = tuple(ans(t, a) for a in T)
            d = cls.setdefault(key, {})
            d[t[2]] = d.get(t[2], 0) + 1
        return sum(max(d.values()) for d in cls.values())

    res = {}
    for q in range(0, qmax + 1):
        best = 0
        for s1 in range(0, q + 1):
            s2max = q - s1
            seconds = [T for k in range(0, s2max + 1) for T in itertools.combinations(addrs, k)]
            for S in itertools.combinations(addrs, s1):
                groups = {}
                for t in triples:
                    groups.setdefault(tuple(ans(t, a) for a in S), []).append(t)
                tot = 0
                for key, group in groups.items():
                    tot += max(best_guess(group, T) for T in seconds)
                best = max(best, tot)
        res[q] = Fraction(best, len(triples))
    print("T3 pointer chain n=%d (N=%d nonzero strings): exact optimum of two-batch algorithms" % (n, N))
    for q in range(qmax + 1):
        bound = Fraction(q, N) + (Fraction(q, N - q) if q < N else 10) + Fraction(1, N)
        simple = Fraction(3 * q + 1, N)
        print("   q=%d optimum=%s=%.4f  proof bound q/N+q/(N-q)+1/N=%.4f  stated 3q/N+1/N=%.4f"
              % (q, res[q], res[q], bound, simple))
        assert res[q] <= bound
        if 2 * q <= N:
            assert bound <= simple
    return res


def T4():
    # matching and perturbation, D = 2R
    for (D, R) in ((32, 16), (64, 32), (128, 64)):
        for rep in range(200):
            f = [rng.randrange(R) for _ in range(D)]
            if rep % 4 == 0:
                f = [x % R for x in range(D)]                # exactly 2-to-1: matching of size exactly D/4
            fib = {}
            for a, y in enumerate(f):
                fib.setdefault(y, []).append(a)
            M = []
            for y, lst in fib.items():
                for i in range(0, len(lst) - 1, 2):
                    M.append((lst[i], lst[i + 1]))
            assert 4 * len(M) >= D
            k = (D - 1) // 16 if D % 16 else D // 16 - 1     # strictly fewer than D/16 changes
            g = list(f)
            # adversarial: change one endpoint of k different pairs
            for (a, b) in rng.sample(M, min(k, len(M))):
                g[a] = (g[a] + 1 + rng.randrange(R - 1)) % R
            valid = sum(g[a] == g[b] for a, b in M)
            assert 4 * valid >= 3 * len(M), (valid, len(M))
    # Hoeffding: P[Bin(t, 3/4) < 2t/3] <= exp(-t/72), exact binomial tails
    for t in (8, 64, 256, 1024):
        p = Fraction(3, 4)
        tail = sum(Fraction(math.comb(t, i)) * p ** i * (1 - p) ** (t - i) for i in range(0, t + 1) if 3 * i < 2 * t)
        assert float(tail) <= math.exp(-t / 72)
    # a list good for a whole class: class = C0 and all maps within 1 change of a fixed 3-set of addresses
    D, R = 32, 16
    f = [rng.randrange(R) for _ in range(D)]
    cls = [list(f)]
    for _ in range(300):
        g = list(f)
        g[rng.randrange(D)] = rng.randrange(R)      # pairwise distance <= 2 < D/16 is false for D=32 (2 = D/16)
        cls.append(g)
    # use the weaker fact actually needed: each member within 1 < D/16 of C0
    fib = {}
    for a, y in enumerate(f):
        fib.setdefault(y, []).append(a)
    M = [(l[i], l[i + 1]) for l in fib.values() for i in range(0, len(l) - 1, 2)]
    t = 64
    found = False
    for attempt in range(50):
        W = [rng.choice(M) for _ in range(t)]
        if all(3 * sum(g[a] == g[b] for a, b in W) >= 2 * t for g in cls):
            found = True
            break
    assert found
    print("T4 Theorem E ingredients: matching >= D/4, >= 3/4 survive < D/16 changes, Hoeffding exp(-t/72),")
    print("   a list of t=64 pairs with >= 2t/3 valid entries for all 301 class members found at attempt", attempt + 1)


def T5():
    # toy WeakPigeon class, D=16 -> R=8; class of 40 random maps
    D, R = 16, 8
    cls = [[rng.randrange(R) for _ in range(D)] for _ in range(40)]
    L = math.log2(len(cls))
    # a randomized nonadaptive solver with success p >= 1/poly: seed = a 6-subset of addresses; it queries
    # the subset and outputs a collision inside it if there is one, else a default pair.
    seeds = list(itertools.combinations(range(D), 6))

    def run(seed, f):
        for a, b in itertools.combinations(seed, 2):
            if f[a] == f[b]:
                return (a, b)
        return (0, 1)

    pmin = min(Fraction(sum(f[run(s, f)[0]] == f[run(s, f)[1]] for s in seeds), len(seeds)) for f in cls)
    # Theorem G: t = ceil(C (L+1)/p) random seeds work for all maps simultaneously (C = 1)
    t = math.ceil((L + 1) / float(pmin))
    ok = 0
    for rep in range(200):
        lst = [rng.choice(seeds) for _ in range(t)]
        if all(any(f[run(s, f)[0]] == f[run(s, f)[1]] for s in lst) for f in cls):
            ok += 1
    # the derived deterministic verified two-batch algorithm with one hardwired good list
    while True:
        lst = [rng.choice(seeds) for _ in range(t)]
        if all(any(f[run(s, f)[0]] == f[run(s, f)[1]] for s in lst) for f in cls):
            break
    batch1 = sorted(set(a for s in lst for a in s))
    for f in cls:
        cands = [run(s, f) for s in lst]                       # computed from batch-1 answers only
        batch2 = set(x for c in cands for x in c)
        out = next(c for c in cands if f[c[0]] == f[c[1]])     # verified with batch-2 answers
        assert out[0] in batch2 and out[1] in batch2 and out[0] != out[1]
        # Theorem F (i) -> (ii): uniform pair among all pairs of batch1 | batch2 succeeds w.p. >= 1/#pairs
        U = sorted(set(batch1) | batch2)
        pairs = list(itertools.combinations(U, 2))
        assert sum(f[a] == f[b] for a, b in pairs) >= 1
    print("T5 Theorems F, G on a toy class (D=16, R=8, 40 maps): min success of the randomized solver %s,"
          % pmin)
    print("   t=%d sampled seeds are simultaneously good in %d/200 trials; derived verified two-batch solver"
          " correct on all maps (batch 1 has %d addresses)" % (t, ok, len(batch1)))


if __name__ == '__main__':
    T1()
    T2()
    T3(2, 4)
    T3(3, 3)
    T3(4, 2)
    T4()
    T5()
    print("ALL TESTS PASSED")
