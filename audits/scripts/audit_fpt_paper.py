#!/usr/bin/env python3
"""Second AI audit of papers/fpt_theorem.tex, Lemma 'One round' (Section 5),
at the field size PRESCRIBED by the paper (h = ceil(log2(12 n 2^D))), exhaustively
over all a in K^3 and all pairs (W_1, W_3) with dim W_1 + dim W_3 <= D.

Method (independent of P_T and theta): pi_a(v) = 0 iff p_v(a_r) = 0 for r = 1,2,3,
so ker pi_a = Z(a_1) & Z(a_2) & Z(a_3) with Z(c) = {v : p_v(c) = 0}; and for any
linear pi, ker Lambda^3 pi = (ker pi) . Lambda^2 V (checked by brute force below).
Standard library only.  Run: python3 audits/scripts/audit_fpt_paper.py
"""
import itertools, math, random
from collections import Counter
random.seed(7)

def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return R
def vec(mask): return {1 << i for i in range(mask.bit_length()) if mask >> i & 1}

def span(gens):
    S = {0}
    for g in gens: S |= {x ^ g for x in S}
    return frozenset(S)

def subspaces(dim_amb, k):
    """all k-dimensional subspaces of F_2^dim_amb as frozensets (k <= 2)"""
    if k == 0: return [frozenset({0})]
    if k == 1: return [frozenset({0, v}) for v in range(1, 1 << dim_amb)]
    return list({frozenset({0, u, v, u ^ v}) for u in range(1, 1 << dim_amb) for v in range(u + 1, 1 << dim_amb)})

def run(n, D):
    h = math.ceil(math.log2(12 * max(1, n) * 2 ** D)); q = 1 << h
    def irreducible(f):
        for g in range(2, 1 << (h // 2 + 1)):
            a, dg = f, g.bit_length() - 1
            while a.bit_length() - 1 >= dg: a ^= g << (a.bit_length() - 1 - dg)
            if a == 0: return False
        return True
    mod = next(f for f in range(q, 2 * q) if irreducible(f))
    def fmul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a >> h: a ^= mod
        return r
    def pv(v, c):                      # p_v(c) = sum v_i c^i
        r, pw = 0, 1
        for i in range(n):
            if v >> i & 1: r ^= pw
            pw = fmul(pw, c)
        return r
    Z = Counter(frozenset(v for v in range(1 << n) if pv(v, c) == 0) for c in range(q))
    kern = Counter()
    for (z1, c1), (z2, c2), (z3, c3) in itertools.product(Z.items(), repeat=3):
        kern[z1 & z2 & z3] += c1 * c2 * c3
    assert sum(kern.values()) == q ** 3
    tr = list(itertools.combinations(range(n), 3)); t_index = {(1 << a) | (1 << b) | (1 << c): i for i, (a, b, c) in enumerate(tr)}
    pairs2 = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(n), 2)]
    def k3(K):                         # (ker pi) . Lambda^2 V as a set of coordinate vectors of Lambda^3
        gens = []
        for v in K:
            if v:
                for m in pairs2:
                    p = mul(vec(v), {m})
                    gens.append(sum(1 << t_index[x] for x in p))
        return span([g for g in gens if g])
    K3 = {K: k3(K) for K in kern}
    # brute-force confirmation of ker Lambda^3 pi = ker pi . Lambda^2 V on random maps F_2^n -> F_2^6
    for _ in range(200):
        img = [random.randrange(64) if random.random() < .8 else 0 for _ in range(n)]
        if random.random() < .5 and n > 2: img[random.randrange(n)] = img[0] ^ img[1]
        K = frozenset(v for v in range(1 << n) if __import__("functools").reduce(lambda p, a: p ^ img[a], [a for a in range(n) if v >> a & 1], 0) == 0)
        ker3 = set()
        for T in range(1 << len(tr)):
            s = set()
            for i, (a, b, c) in enumerate(tr):
                if T >> i & 1: s ^= mul(mul(vec(img[a]), vec(img[b])), vec(img[c]))
            if not s: ker3.add(T)
        assert ker3 == set(k3(K)), "kernel criterion"
    worst = 0; npairs = 0
    for d1 in range(0, D + 1):
        for W1 in subspaces(n, d1):
            for d3 in range(0, D - d1 + 1):
                for W3 in subspaces(len(tr), d3):
                    bad = sum(c for K, c in kern.items() if len(K & W1) > 1 or len(K3[K] & W3) > 1)
                    worst = max(worst, bad); npairs += 1
    print("n=%d D=%d: K=F_%d, %d values of a, %d distinct kernels; %d pairs (W_1,W_3); worst number of bad a: %d (lemma: <= %d); non-injective a: %d"
          % (n, D, q, q ** 3, len(kern), npairs, worst, q ** 3 // 3, q ** 3 - kern[frozenset({0})]))
    assert 3 * worst <= q ** 3

run(4, 1); run(4, 2); run(5, 1); run(5, 2)

# arithmetic of the proof of Proposition 'proj'
for D in list(range(0, 60)) + [48 * t * t for t in range(1, 40)]:
    for n in [1, 2, 5, 100, 10 ** 4, 10 ** 9, 10 ** 30, 2 ** 300]:
        seq = [n]
        while seq[-1] > 256 * (D + 1):
            nxt = 3 * math.ceil(math.log2(12 * max(1, seq[-1])) + D)
            assert nxt <= 3 * D + 3 * math.log2(seq[-1]) + 14 and 2 * nxt <= seq[-1]
            seq.append(nxt)
        assert seq[-1] <= 256 * (D + 1) and seq[-1] <= n
        if len(seq) > 1: assert sum(seq[1:]) <= 2 * seq[1]
print("Proposition (projection family): recursion, halving, final dimension <= min(n, 256(D+1)), sum of exponents <= 2 n_1: OK on the grid")
# skeleton count and the tuple count
for t in range(0, 30):
    assert sum(2 ** (m * (m - 1) // 2) * (2 ** (2 * t)) ** m for m in range(0, 2 * t + 1)) <= (2 * t + 1) * (2 ** (2 * t)) ** (2 * t) * 2 ** (t * (2 * t - 1))
print("skeleton count bound: OK for t < 30")
