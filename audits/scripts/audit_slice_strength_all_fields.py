"""Audit run 161 (second AI audit): papers/slice_strength_all_fields.tex. Standard library only.
(1) Lemma (pivot lemma) in the polynomial ring F_p[X_1..X_q] (NOT the square-free quotient), p = 2, 3, 5:
    random f = sum l_i g_i; every multilinear support element a with no other support element b <= a (Gale)
    must contain a pivot of the reduced echelon basis (pivot = lowest index) of span(l_i).
(2) Exact S_{d-1,1}(f) over F_2 = least dim of a space K of linear forms with f in (K), all subspaces, for the
    hitting-set construction (d = 3, q = n + m <= 7) and comparison with hs.
(3) Antichain property and hs / hs_k values for the four constructions (slice, twin d = 4 and d >= 5, copies, mirror)
    on random instances.
Usage: python3 audit_slice_strength_all_fields.py"""
import itertools, random
from collections import defaultdict
def padd(f, g, p):
    h = defaultdict(int, f)
    for m, c in g.items(): h[m] = (h[m] + c) % p
    return {m: c for m, c in h.items() if c}
def pmul(f, g, p):
    h = defaultdict(int)
    for m1, c1 in f.items():
        for m2, c2 in g.items():
            m = tuple(sorted(m1 + m2)); h[m] = (h[m] + c1 * c2) % p
    return {m: c for m, c in h.items() if c}
def gale_le(b, a): return len(a) == len(b) and all(x <= y for x, y in zip(sorted(b), sorted(a)))
def echelon(forms, q, p):
    """forms: list of dicts var -> coeff. Reduced echelon, pivot = lowest variable index. Returns list of dense rows."""
    rows = [[f.get(v, 0) % p for v in range(q)] for f in forms]; piv = []; r = 0
    for c in range(q):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r], rows[k] = rows[k], rows[r]; inv = pow(rows[r][c], p - 2, p); rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]: t = rows[i][c]; rows[i] = [(x - t * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    return rows[:r], piv
def test_lemma(trials, seed):
    rng = random.Random(seed); checked = 0
    for _ in range(trials):
        p = rng.choice([2, 3, 5]); q = rng.randint(4, 7); d = rng.choice([3, 4]); s = rng.randint(1, 3)
        f = {}; forms = []
        monos = list(itertools.combinations_with_replacement(range(q), d - 1))
        for _ in range(s):
            l = {v: rng.randrange(p) for v in rng.sample(range(q), rng.randint(1, 3))}; l = {v: c for v, c in l.items() if c}
            if not l: continue
            g = {m: rng.randrange(1, p) for m in rng.sample(monos, rng.randint(1, 4))}
            forms.append(l); f = padd(f, pmul({(v,): c for v, c in l.items()}, g, p), p)
        if not forms: continue
        _, piv = echelon(forms, q, p)
        for a in f:
            if len(set(a)) < d: continue
            if any(b != a and gale_le(b, a) for b in f): continue
            checked += 1
            if not set(a) & set(piv): return "FAIL", p, forms, f, a
    return "lemma: %d Gale-minimal multilinear support elements checked, all contain a pivot" % checked
def subspaces(n):
    seen = {frozenset({0})}; fr = [frozenset({0})]
    while fr:
        nx = []
        for S in fr:
            for v in range(1, 1 << n):
                if v not in S:
                    S2 = frozenset(S | {x ^ v for x in S})
                    if S2 not in seen: seen.add(S2); nx.append(S2)
        fr = nx
    return seen
def in_ideal_f2(f, K, q):
    """f: dict monomial tuple -> 1 over F_2 in the polynomial ring; K: set of linear forms as bitmasks."""
    forms = [{v: 1 for v in range(q) if x >> v & 1} for x in K if x]
    rows, piv = echelon(forms, q, 2) if forms else ([], [])
    sub = {pv: [v for v in range(q) if rows[i][v] and v != pv] for i, pv in enumerate(piv)}
    out = defaultdict(int)
    for m in f:
        terms = [()]
        for v in m:
            if v in sub: terms = [t + (w,) for t in terms for w in sub[v]]
            else: terms = [t + (v,) for t in terms]
        for t in terms: out[tuple(sorted(t))] ^= 1
    return not any(out.values())
def hs(fam, k=1):
    univ = sorted(set().union(*fam))
    cands = list(itertools.combinations(univ, k))
    cands = [c for c in cands if any(set(c) <= set(m) for m in fam)]
    for size in range(0, len(fam) + 1):
        for H in itertools.combinations(cands, size):
            if all(any(set(c) <= set(m) for c in H) for m in fam): return size
def antichain(fam): return not any(a != b and gale_le(a, b) for a in fam for b in fam)
def test_exact(seed):
    rng = random.Random(seed); subs = {}; res = []
    for _ in range(12):
        n = rng.randint(3, 4); m = 7 - n if n == 4 else rng.randint(2, 4)
        sets = sorted(rng.sample(list(itertools.combinations(range(1, n + 1), 2)), min(m, n * (n - 1) // 2))); m = len(sets); q = n + m
        fam = [tuple(S) + (q + 1 - i,) for i, S in enumerate(sets, 1)]
        assert antichain(fam)
        f = {tuple(x - 1 for x in mm): 1 for mm in fam}
        if q not in subs: subs[q] = sorted(subspaces(q), key=len)
        S = next(len(K).bit_length() - 1 for K in subs[q] if in_ideal_f2(f, K, q))
        res.append((n, m, hs([set(x) for x in sets]), hs(fam), S))
        if not (res[-1][2] == res[-1][3] == res[-1][4]): return "FAIL", res[-1], sets
    return "exact S_{2,1} over F_2 (all subspaces) = hs(supp) = hs(original): " + str(res)
def test_constructions(seed):
    rng = random.Random(seed); out = []
    for trial in range(60):
        n = rng.randint(4, 6); E = sorted(rng.sample(list(itertools.combinations(range(1, n + 1), 2)), min(rng.randint(3, 7), n * (n - 1) // 2)))
        vc = hs([set(e) for e in E]); q = 2 * n
        twin = [(u, v, q + 1 - u, q + 1 - v) for u, v in E]
        assert antichain(twin) and hs(twin) == vc and hs(twin, 2) <= vc, ("twin", E)
        for extra, where in ((1, "above"), (2, "above"), (2, "below")):
            fam = []
            for i, (u, v) in enumerate(E):
                blk = tuple(range(q + 1 + i * extra, q + 1 + (i + 1) * extra)) if where == "above" else tuple(range(-(i + 1) * extra, -i * extra))
                fam.append((u, v, q + 1 - u, q + 1 - v) + blk)
            assert antichain(fam) and hs(fam) == vc, ("twin d>=5", E, where)
        # copies: r = 2, k = 2 or 3, private block of 1 or 2, blocks of larger i lower; vertices 0..n-1, c_t(j) = t n + j
        E0 = [(u - 1, v - 1) for u, v in E]; m = len(E0)
        for k in (2, 3):
            for pb in (1, 2):
                top = k * n; fam = []
                for i, e in enumerate(E0):
                    blk = tuple(top + (m - 1 - i) * pb + x for x in range(pb))
                    fam.append(tuple(t * n + j for t in range(k) for j in e) + blk)
                assert antichain(fam), ("copies", E0, k, pb)
                assert hs(fam) == vc and hs(fam, k) == vc, ("copies values", E0, k, pb, hs(fam), hs(fam, k), vc)
        for k in (2, 3):
            fam = [tuple((t * n + j) if t % 2 == 0 else (t * n + n - 1 - j) for t in range(k) for j in e) for e in E0]
            assert antichain(fam), ("mirror", E0, k)
            assert hs(fam) == vc and hs(fam, k) == vc, ("mirror values", E0, k)
        out.append(vc)
    return "constructions: antichain, hs = hs_k = vc on %d random graphs (twin d = 4, 5, 6; copies k = 2, 3; mirror k = 2, 3)" % len(out)
if __name__ == "__main__":
    print(test_lemma(4000, 161)); print(test_exact(161)); print(test_constructions(161))
    # the non-antichain example of Section 5
    f = {}
    for i in (0, 1):
        for j in (2, 3):
            for k in (4, 5): f[(i, j, k)] = 1
    S = next(len(K).bit_length() - 1 for K in sorted(subspaces(6), key=len) if in_ideal_f2(f, K, 6))
    print("(x0+x1)(x2+x3)(x4+x5): S_{2,1} over F_2 =", S, " hs =", hs(list(f)), " antichain:", antichain(list(f)))
