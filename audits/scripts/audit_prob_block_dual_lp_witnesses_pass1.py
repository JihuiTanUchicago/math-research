#!/usr/bin/env python3
"""Audit run 223: CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md (T1-T7) and
CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md (T7b, T8). Standard library only. About 10 s."""
import itertools, random, math
from fractions import Fraction as Fr
random.seed(223)

# ---------- GF(2^e)
def gf(e):
    poly = {2: 0b111, 3: 0b1011, 4: 0b10011}[e]; q = 1 << e
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a & q: a ^= poly
        return r
    return q, mul

def design(e, R):
    q, mul = gf(e)
    I = list(range(R))
    blocks = {(a, b): frozenset((i, mul(a, i) ^ b) for i in I) for a in range(q) for b in range(q)}
    return q, I, blocks

# T1: linear design
for e, R in [(2, 3), (2, 4), (3, 5), (3, 8), (4, 6)]:
    q, I, blocks = design(e, R)
    V = [(i, y) for i in I for y in range(q)]
    cnt = {}
    for B in blocks.values():
        assert len(B) == R
        for pr in itertools.combinations(sorted(B), 2):
            cnt[pr] = cnt.get(pr, 0) + 1
    for u, v in itertools.combinations(V, 2):
        assert cnt.get((u, v), 0) == (1 if u[0] != v[0] else 0)
print("T1 design: q^2 blocks of R points, every pair in distinct columns in exactly one block, same column in none: OK for (q,R) = (4,3),(4,4),(8,5),(8,8),(16,6)")

# T2: greedy rainbow witness
def block_of(blocks_by_pair, u, v): return blocks_by_pair[(min(u, v), max(u, v))]
tot = 0; minslack = None
for e, R, k in [(3, 8, 5), (3, 8, 8), (4, 6, 6), (4, 12, 9)]:
    q, I, blocks = design(e, R)
    bp = {}
    for key, B in blocks.items():
        for pr in itertools.combinations(sorted(B), 2): bp[pr] = key
    for trial in range(400):
        cols = random.sample(I, k)
        if trial % 4 == 0:   # structured: many points on one block
            key = random.choice(list(blocks)); Bl = sorted(blocks[key])
            K = random.sample(Bl, min(k - 2, len(Bl)))
            used = {v[0] for v in K}
            rest = [c for c in I if c not in used]
            K += [(c, random.randrange(q)) for c in random.sample(rest, k - len(K))]
        else:
            K = [(c, random.randrange(q)) for c in cols]
        random.shuffle(K)
        J = [K[0], K[1]]; Jb = {block_of(bp, K[0], K[1])}
        for v in K[2:]:
            if all(v not in blocks[b] for b in Jb):
                for u in J: Jb.add(block_of(bp, u, v))
                J.append(v)
        j = len(J)
        assert len(Jb) == j * (j - 1) // 2          # pairs of J use distinct blocks
        for b in Jb: assert len(blocks[b] & set(J)) == 2   # no block has 3 points of J
        for v in K:
            if v not in J: assert any(v in blocks[b] for b in Jb)   # covering
        allb = {block_of(bp, u, v) for u, v in itertools.combinations(K, 2)}
        assert len(allb) >= len(Jb)
        tot += 1
print("T2 greedy witness J (no three in a block, C(j,2) distinct blocks, K minus J covered): %d sets OK" % tot)

# T3: exact probability of a k-clique in the thinned design, tiny case, against the union bound per witness size
e, R, k = 2, 3, 3
q, I, blocks = design(e, R)
keys = list(blocks)
p = Fr(1, 2)
# P[G has triangle]: triangles = triples in distinct columns; in one block (1 block) or three blocks
bp = {}
for key, B in blocks.items():
    for pr in itertools.combinations(sorted(B), 2): bp[pr] = key
V = [(i, y) for i in I for y in range(q)]
ub = Fr(0); ntri = 0
for T in itertools.combinations(V, 3):
    if len({v[0] for v in T}) < 3: continue
    nb = len({bp[pr] for pr in itertools.combinations(T, 2)})
    assert nb in (1, 3)
    ub += Fr(1, 2 ** nb) * p ** 3; ntri += 1
print("T3 tiny case q=4, R=k=3: %d candidate triangles, first-moment bound sum 2^-b(K) p^3 = %s (each term <= 2^-C(j,2) p^C(k,2) with j = 2 or 3)" % (ntri, ub))

# T4: hypergeometric bound used for E_P h
for Rr in range(4, 26):
    for kk in range(2, Rr + 1):
        for l in range(1, kk + 1):
            assert Fr(math.comb(Rr - l, kk - l), math.comb(Rr, kk)) <= Fr(kk, Rr) ** l
print("T4 Pr[fixed l-set inside a uniform k-subset of R] <= (k/R)^l: exact, R <= 25: OK")

# T5: parameter inequalities in the log domain, L = 2^E
def params(E, eta, dfrac=0.5):
    lnL = E * math.log(2)
    lnR = (2.5 + 3 * eta) * lnL; lnal = (1 + eta) * lnL; lnk = (1.5 + eta) * lnL
    delta = dfrac * eta / (2 * (2.5 + 3 * eta))
    return lnL, lnR, lnal, lnk, delta
print("T5 (eta = 0.05, delta = half of its upper limit; L = log2 m = 2^E; all quantities in natural logs)")
for E in [10, 20, 40, 100, 400, 1000, 4000]:
    eta = 0.05
    lnL, lnR, lnal, lnk, delta = params(E, eta)
    # (a) alpha k log2 R <= R^(1-2 delta)
    a_ok = lnal + lnk + math.log(lnR / math.log(2)) <= (1 - 2 * delta) * lnR
    # (b) c >= 1 : delta (alpha-1)/8 >= 1
    c_ok = math.log(delta / 8) + lnal >= 0
    # (c) domination for l0 in 2..c: R^(-l(l-1)/(alpha-1)) >= 2 R^(-delta l/2); worst l = c gives exponent >= -delta l/8
    d_ok = (3 * delta * 2 / 8) * lnR >= math.log(2)
    # (d) lemma of Section 2: log2 of union bound, divided by L^2
    L2 = 2 * lnL
    pos = math.exp(lnk + math.log(2 * lnk + lnR) - math.log(math.log(2)) - L2)   # k log2(k^2 R) / L^2
    neg = math.exp(2 * lnk - lnal + math.log(lnR / math.log(2)) - L2)            # k^2 log2 R / alpha / L^2
    expo = 0.5 + pos - neg
    # (e) e_s <= m^-10 : (delta c /4) log2 R >= 10 L + ..., c ~ delta alpha/8
    e_ok = math.log(delta * delta / 32) + lnal + math.log(lnR / math.log(2)) >= math.log(12) + lnL
    print("  E=%5d: alpha k log R <= R^(1-2delta): %s; c >= 1: %s; domination: %s; union-bound exponent/L^2 = %.3g; e_s <= m^-12 at s = R^(delta c/4): %s"
          % (E, a_ok, c_ok, d_ok, expo, e_ok))

# T6/T7: telescoping dual witness in a toy model: blocks of W = 4 bits, core h = x1 AND x2,
# core P = {1100} (light, h = 1), core N = heavy points with h = 0. The class of tests is a sample of
# monotone functions FILTERED by the hypothesis the proof uses: E_{P_i} g - E_{N_i} g <= eps0 for all i.
W = 4
def monotone_sample_w(nbits, count):
    fs = set(); N = 1 << nbits
    while len(fs) < count:
        if random.random() < 0.6:
            w = [random.choice([0, 0, 1]) if i % W < 2 else random.randint(0, 3) for i in range(nbits)]
            th = random.randint(1, max(1, sum(w)))
            f = tuple(1 if sum(w[i] for i in range(nbits) if x >> i & 1) >= th else 0 for x in range(N))
        else:
            terms = [random.getrandbits(nbits) | (1 << random.randrange(nbits)) for _ in range(random.randint(1, 4))]
            f = tuple(1 if any(x & t == t for t in terms) else 0 for x in range(N))
        if 0 < sum(f) < N: fs.add(f)
    return list(fs)

def run_toy(M, coreP, coreN, nfun, eps0):
    nb = W * M
    def dist(i, kind):
        d = {0: Fr(1)}
        for b in range(i + 1):
            core = coreN if (b < i or kind == 'N') else coreP
            nd = {}
            for x, w in d.items():
                for y, wy in core.items():
                    z = x | (y << (W * b)); nd[z] = nd.get(z, 0) + w * wy
            d = nd
        return d
    Ps = [dist(i, 'P') for i in range(M)]; Ns = [dist(i, 'N') for i in range(M)]
    ev = lambda d, g: sum(w * g[x] for x, w in d.items())
    f = tuple(1 if any((x >> (W * b)) & 3 == 3 for b in range(M)) else 0 for x in range(1 << nb))
    assert all(ev(P, f) == 1 for P in Ps) and all(ev(Nn, f) == 0 for Nn in Ns)
    full = (1 << nb) - 1
    G = [g for g in monotone_sample_w(nb, nfun) if max(ev(Ps[i], g) - ev(Ns[i], g) for i in range(M)) <= eps0]
    eps = eps0; lo = 0; hi = -1
    for g in G:
        v0 = sum(ev(Ps[i], g) - ev(Ns[i], g) for i in range(M))
        assert -1 <= v0 <= M * eps
        lo = min(lo, v0); hi = max(hi, v0)
        v = (v0 - M * eps * (g[full] - g[0])) / (1 + M * eps)
        assert -1 <= v <= 0
        dPN = v0 / M; assert dPN <= eps and -dPN <= Fr(1, M)      # LP_AFFINE Section 2, averaged pair
        vv = ((v0 / M) - eps * (g[full] - g[0])) / (eps + Fr(1, M))  # robust corollary, alpha = eps, beta = 1/M
        assert -1 <= vv <= 0
    return len(G), lo, hi, (M - M * eps) / (1 + M * eps)
for M, coreP, coreN, eps0 in [
    (2, {0b0011: Fr(1)}, {0b1101: Fr(1, 2), 0b1110: Fr(1, 2)}, Fr(1, 16)),
    (3, {0b0011: Fr(1)}, {0b1101: Fr(1, 2), 0b1110: Fr(1, 2)}, Fr(1, 16)),
    (3, {0b0011: Fr(1)}, {0b1101: Fr(3, 8), 0b1110: Fr(3, 8), 0b1100: Fr(1, 4)}, Fr(1, 8)),
    (3, {0b0011: Fr(1, 2), 0b0111: Fr(1, 2)}, {0b1101: Fr(1, 2), 0b1110: Fr(1, 2)}, Fr(0))]:
    ng, lo, hi, val = run_toy(M, coreP, coreN, 1200, eps0)
    print("T6/T7 toy chain M=%d, eps0=%s: %d tests pass the core hypothesis; <mu0,g> ranges in [%s, %s] within [-1, M eps]; corrected mu in [-1,0]; averaged pair and robust corollary OK; certified value %s" % (M, eps0, ng, lo, hi, val))

# T8: LP_AFFINE Section 1 (sampling + threshold) and Section 3 (count of circuits)
r = 4
N = 1 << r
h = tuple(1 if bin(x).count("1") >= 2 else 0 for x in range(N))
ok = 0
for trial in range(300):
    # a mixture of monotone functions with margin: G(x) - G(y) > eps for h(x)=1,h(y)=0 (built from h plus noise functions)
    fam = [h] * 3 + monotone_sample_w(r, 4)
    wts = [Fr(random.randint(1, 5)) for _ in fam]; s = sum(wts); wts = [w / s for w in wts]
    Gv = [sum(w * g[x] for w, g in zip(wts, fam)) for x in range(N)]
    marg = min(Gv[x] for x in range(N) if h[x]) - max(Gv[x] for x in range(N) if not h[x])
    if marg <= 0: continue
    eps = marg * Fr(9, 10)
    J = math.ceil(8 * (r + 1) * math.log(2) / float(eps) ** 2) + 1
    J = min(J, 4000)
    samp = random.choices(fam, weights=[float(w) for w in wts], k=J)
    cntv = [sum(g[x] for g in samp) for x in range(N)]
    if max(abs(Fr(cntv[x], J) - Gv[x]) for x in range(N)) <= eps / 4:
        th = min(cntv[x] for x in range(N) if h[x])
        assert all((cntv[x] >= th) == bool(h[x]) for x in range(N)); ok += 1
print("T8 sampling + cardinality threshold recovers h whenever the sample is eps/4-uniformly close: %d cases OK" % ok)
# count of syntactic circuits for tiny (n, s): exact number of distinct functions <= bound
def count_funcs(n, s):
    N = 1 << n
    base = [tuple(x >> i & 1 for x in range(N)) for i in range(n)] + [tuple([0] * N), tuple([1] * N)]
    seen = set(base); layers = {0: set(base)}
    # functions computable with <= s gates (tree-like reuse allowed through enumeration of gate sequences)
    states = {frozenset(base)}
    for step in range(s):
        new = set()
        for st in states:
            for a, b in itertools.combinations_with_replacement(sorted(st), 2):
                for op in (0, 1):
                    g = tuple((x & y) if op == 0 else (x | y) for x, y in zip(a, b))
                    if g not in st: new.add(st | {g})
        states |= new
        for st in new: seen |= st
    return len(seen)
for n, s in [(2, 2), (3, 2), (3, 3)]:
    c = count_funcs(n, s); bound = (2 * (n + s + 2) ** 2) ** s * (n + s + 2)
    assert c <= bound
    print("T8b functions of %d inputs with at most %d gates: %d <= syntactic bound %d" % (n, s, c, bound))
