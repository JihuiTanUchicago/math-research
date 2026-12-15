#!/usr/bin/env python3
"""Audit run 241, pass 1: proofs/MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md (round 21).

Standard library only; exact rational arithmetic where an identity or inequality of the note is compared.
T1 Section 2b: the scan matching; unmatched = max(0, max prefix deficit); <= 4 matches per available column;
   every match precedes its outside column.
T2 Section 2b: the pointwise inequality (4) on M = all 7 nonzero columns of F_2^3 (r = 7, |O_u| = 4), every
   nonzero u, every X inside H_u, for weighted thresholds (b = 1), compositions with a common order (b = 1),
   block compositions (b = 2) and random monotone functions with a greedy chain partition.
T3 Section 2c: E[sum over available inside i of D_i g(X) | u, p] = (1 - p) F_u'(p) (derivative of the
   polynomial), and the unconditioned increment <= (1/o(u)) (4 (1 - p) F_u' + E B) for fixed p (r = 15).
T4 Section 2a: mean of Z_i; pairwise independence of the Z_i on the r = 7 matrix for uniform u (t = 2);
   Hoeffding bound exp(-j/50) against the exact law of D_j for independent Z_i; exact Pr[B >= m] and E[B];
   variance of a sample mean without replacement <= 25/(4t).
T5 Section 3: for one order the pointwise condition for all X is equivalent to (1); the negative control
   (OR of m disjoint ANDs): every total order serves at most m + 1 of the 2^m sets X_S (exhaustive m = 3, 4).
T6 Section 4: increment of a monotone composition <= sum of the primitive increments.
T7 Section 5: p H'(p) = E[number of selected pivotal coordinates] <= w H(p) for random width-w DNFs; the
   intervals; the explicit range w <= sqrt(r)/66 with exact binomial tails.
"""
import itertools, math, random
from fractions import Fraction as F

random.seed(2411)
pc = lambda m: bin(m).count("1")
dot = lambda u, c: pc(u & c) & 1


# ---------------------------------------------------------------- T1
def scan(seq):
    """seq: list of 'o' (outside), 'a' (available inside), 's' (selected). Returns (unmatched, matches)."""
    pool, unmatched, matches = [], 0, []
    for pos, s in enumerate(seq):
        if s == "a":
            pool += [pos] * 4
        elif s == "o":
            if pool:
                matches.append((pos, pool.pop(0)))
            else:
                unmatched += 1
    return unmatched, matches


def deficit(seq):
    d, best = 0, 0
    for s in seq:
        d += {"o": 1, "a": -4, "s": 0}[s]
        best = max(best, d)
    return best


for _ in range(20000):
    seq = [random.choice("ooooaas") for _ in range(random.randint(0, 40))]
    un, ms = scan(seq)
    assert un == deficit(seq)
    assert all(i < e for e, i in ms)
    cnt = {}
    for e, i in ms:
        cnt[i] = cnt.get(i, 0) + 1
    assert all(v <= 4 for v in cnt.values())
    assert un + len(ms) == seq.count("o")
print("T1 ok: unmatched = max(0, max prefix deficit) on 20000 random scans")


# ---------------------------------------------------------------- T2
def is_monotone(g, r):
    return all(g[x] <= g[x | (1 << i)] for x in range(1 << r) for i in range(r))


def dominates(g, r, i, j):
    """(1): g(Z+i) >= g(Z+j) for all Z excluding i, j."""
    bi, bj = 1 << i, 1 << j
    return all(g[z | bi] >= g[z | bj] for z in range(1 << r) if not z & (bi | bj))


def is_chain(g, r, order):
    return all(dominates(g, r, order[a], order[b]) for a in range(len(order)) for b in range(a + 1, len(order)))


def greedy_chains(g, r):
    dom = [[dominates(g, r, i, j) for j in range(r)] for i in range(r)]
    chains = []
    for i in sorted(range(r), key=lambda i: -sum(dom[i])):
        for ch in chains:
            # insert i at the first position where the chain stays a chain
            for pos in range(len(ch) + 1):
                if all(dom[c][i] for c in ch[:pos]) and all(dom[i][c] for c in ch[pos:]):
                    ch.insert(pos, i)
                    break
            else:
                continue
            break
        else:
            chains.append([i])
    assert all(is_chain(g, r, ch) for ch in chains)
    return chains


def check4(g, r, cols, chains):
    """Pointwise (4) for every nonzero u and every X inside H_u. Returns the number of pairs checked."""
    n = 0
    k = max(cols).bit_length()
    for u in range(1, 1 << k):
        H = [i for i in range(r) if not dot(u, cols[i])]
        O = [i for i in range(r) if dot(u, cols[i])]
        for sub in range(1 << len(H)):
            X = sum(1 << H[a] for a in range(len(H)) if sub >> a & 1)
            D = lambda i: g[X | (1 << i)] - g[X]
            lhs = sum(D(e) for e in O)
            inside = sum(D(i) for i in H if not X >> i & 1)
            B = 0
            for ch in chains:
                seq = ["o" if i in O else ("s" if X >> i & 1 else "a") for i in ch]
                B += deficit(seq)
                # the matching itself: matched outside increments are dominated
                for epos, ipos in scan(seq)[1]:
                    assert D(ch[epos]) <= D(ch[ipos])
            assert lhs <= 4 * inside + B, (u, X, lhs, inside, B)
            n += 1
    return n


def threshold(r, w, th):
    return [int(sum(w[i] for i in range(r) if x >> i & 1) >= th) for x in range(1 << r)]


def rand_dnf(r, terms, width):
    ts = [sum(1 << i for i in random.sample(range(r), random.randint(1, width))) for _ in range(terms)]
    return [int(any(x & t == t for t in ts)) for x in range(1 << r)], ts


r7, cols7 = 7, list(range(1, 8))
tot = 0
bs = []
for trial in range(300):
    kind = trial % 4
    if kind == 0:  # weighted threshold, real weights
        w = [random.random() * random.choice([1, 1, 10]) for _ in range(r7)]
        g = threshold(r7, w, random.random() * sum(w))
        chains = [sorted(range(r7), key=lambda i: -w[i])]
    elif kind == 1:  # monotone composition of thresholds with a common order
        base = sorted(random.random() for _ in range(r7))[::-1]
        perm = random.sample(range(r7), r7)
        parts = []
        for _ in range(3):
            w = sorted((random.random() for _ in range(r7)), reverse=True)
            ww = [0] * r7
            for a, i in enumerate(perm):
                ww[i] = w[a]
            parts.append(threshold(r7, ww, random.random() * sum(ww)))
        phi = random.choice([lambda a, b, c: a & b | c, lambda a, b, c: (a | b) & c, lambda a, b, c: int(a + b + c >= 2)])
        g = [phi(parts[0][x], parts[1][x], parts[2][x]) for x in range(1 << r7)]
        chains = [perm]
    elif kind == 2:  # two blocks, thresholds inside, AND / OR outside
        perm = random.sample(range(r7), r7)
        blocks = [perm[:3], perm[3:]]
        parts, chains = [], []
        for blk in blocks:
            w = [random.random() if i in blk else 0 for i in range(r7)]
            parts.append(threshold(r7, w, max(1e-9, random.random() * sum(w))))
            chains.append(sorted(blk, key=lambda i: -w[i]))
        op = random.choice([lambda a, b: a & b, lambda a, b: a | b])
        g = [op(parts[0][x], parts[1][x]) for x in range(1 << r7)]
    else:  # random monotone DNF, greedy chain partition
        g, _ = rand_dnf(r7, random.randint(1, 5), 4)
        chains = greedy_chains(g, r7)
    assert is_monotone(g, r7)
    assert all(is_chain(g, r7, ch) for ch in chains)
    assert sorted(i for ch in chains for i in ch) == list(range(r7))
    bs.append(len(chains))
    tot += check4(g, r7, cols7, chains)
print("T2 ok: (4) holds pointwise on %d (g, u, X) triples; chain counts used: %s" % (tot, sorted(set(bs))))


# ---------------------------------------------------------------- T3
def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def ppow(a, n):
    out = [F(1)]
    for _ in range(n):
        out = pmul(out, a)
    return out


def peval(a, p):
    return sum(c * p ** i for i, c in enumerate(a))


def pder(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


P, Q = [F(0), F(1)], [F(1), F(-1)]  # p and 1 - p
r15, cols15 = 15, list(range(1, 16))
checked = 0
for trial in range(6):
    w = [random.random() for _ in range(r15)]
    th = random.random() * sum(w) * 0.6
    order = sorted(range(r15), key=lambda i: -w[i])
    val = lambda X: int(sum(w[i] for i in range(r15) if X >> i & 1) >= th)
    for p in (F(1, 4), F(1, 3), F(1, 2)):
        lhs_tot, rhs_tot = F(0), F(0)
        for u in range(1, 16):
            H = [i for i in range(r15) if not dot(u, cols15[i])]
            O = [i for i in range(r15) if dot(u, cols15[i])]
            h = len(H)
            Fu, avail, out, EB = [F(0)], F(0), F(0), F(0)
            for sub in range(1 << h):
                X = sum(1 << H[a] for a in range(h) if sub >> a & 1)
                gx = val(X)
                s = pc(sub)
                wt = p ** s * (1 - p) ** (h - s)
                if gx:
                    Fu = padd(Fu, pmul(ppow(P, s), ppow(Q, h - s)))
                avail += wt * sum(val(X | 1 << i) - gx for i in H if not X >> i & 1)
                out += wt * sum(val(X | 1 << e) - gx for e in O)
                EB += wt * deficit(["o" if i in O else ("s" if X >> i & 1 else "a") for i in order])
            assert avail == (1 - p) * peval(pder(Fu), p)
            assert out <= 4 * avail + EB
            # actual marginal of u is o(u) / (r 2^(k-1)) = 8/(15*8) = 1/15; given u, e uniform on O_u
            lhs_tot += F(1, 15) * out / len(O)
            rhs_tot += F(1, 15) * (4 * avail + EB) / len(O)
            checked += 1
        assert lhs_tot <= rhs_tot
print("T3 ok: (1-p) F_u' identity exact and increment <= (4 (1-p) F_u' + E B)/o(u) on %d (g, p, u)" % checked)

# ---------------------------------------------------------------- T4
for p in (F(1, 4), F(1, 3), F(1, 2)):
    mean = F(1, 2) * 1 + F(1, 2) * (1 - p) * (-4)
    assert mean == F(1, 2) - 2 * (1 - p) and mean <= F(-1, 2)
# pairwise independence of (mask_i, mask_j) for uniform u in F_2^3 (zero included), any two distinct columns
for i, j in itertools.combinations(range(7), 2):
    cnt = {}
    for u in range(8):
        key = (dot(u, cols7[i]), dot(u, cols7[j]))
        cnt[key] = cnt.get(key, 0) + 1
    assert sorted(cnt.values()) == [2, 2, 2, 2]


def law_D(p, J):
    """Exact law of (D_j, running max) is too big; return Pr[D_j > 0] for j <= J and Pr[B >= m] by DP on
    (current D, has the walk reached level m)."""
    probs = {1: 0.5, -4: 0.5 * (1 - p), 0: 0.5 * p}
    cur = {0: 1.0}
    pos = []
    for j in range(1, J + 1):
        nxt = {}
        for d, q in cur.items():
            for z, pz in probs.items():
                nxt[d + z] = nxt.get(d + z, 0.0) + q * pz
        cur = nxt
        pos.append(sum(q for d, q in cur.items() if d > 0))
    return pos


def tail_B(p, J, m):
    probs = {1: 0.5, -4: 0.5 * (1 - p), 0: 0.5 * p}
    cur, hit = {0: 1.0}, 0.0
    for j in range(J):
        nxt = {}
        for d, q in cur.items():
            for z, pz in probs.items():
                if d + z >= m:
                    hit += q * pz
                else:
                    nxt[d + z] = nxt.get(d + z, 0.0) + q * pz
        cur = nxt
    return hit


worst = 0.0
for p in (0.25, 0.375, 0.5):
    pos = law_D(p, 300)
    for j, q in enumerate(pos, 1):
        assert q <= math.exp(-j / 50.0) + 1e-15
        worst = max(worst, q / math.exp(-j / 50.0))
    EB = sum(tail_B(p, 300, m) for m in range(1, 60))
    for m in range(1, 30):
        assert tail_B(p, 300, m) <= sum(math.exp(-j / 50.0) for j in range(m, 301))
    print("   p = %.3f: independent model, list length 300: E[B] = %.4f, Pr[B >= 1] = %.4f" % (p, EB, tail_B(p, 300, 1)))
print("T4a ok: Pr[D_j > 0] <= exp(-j/50) for j <= 300 (largest ratio %.3f); tails of B below the union bound" % worst)
# sample mean without replacement: variance <= 25/(4t), exhaustive subsets
for _ in range(200):
    j = random.randint(4, 9)
    t = random.randint(2, j - 1)
    pop = [F(random.choice([1, -4, 0])) for _ in range(j)]
    mu = sum(pop) / j
    subs = list(itertools.combinations(range(j), t))
    var = sum((sum(pop[i] for i in s) / t - mu) ** 2 for s in subs) / len(subs)
    assert var <= F(25, 4 * t)
print("T4b ok: variance of the sample mean <= 25/(4t) (200 populations, exhaustive subsets)")
print("   Chebyshev: 16 * 25/(4t) = 100/t; needs t >= 200, that is r >= 200^4 = %d" % 200 ** 4)
print("   Hoeffding: exp(-2 (j/2)^2/(25 j)) = exp(-j/50); exp(-2 (t/4)^2/(25 t)) = exp(-t/200)")
for rr in (10 ** 12, 10 ** 16, 10 ** 20):
    t = int(round(rr ** 0.25))
    print("   r = 1e%d: t = %d, r^2 * 2 exp(-t/200) = %.3g" % (round(math.log10(rr)), t, rr * rr * 2 * math.exp(-t / 200.0)))


# ---------------------------------------------------------------- T5
def prefix_property(g, r, order, X):
    absent = [i for i in order if not X >> i & 1]
    piv = [g[X | 1 << i] - g[X] for i in absent]
    return all(piv[a] >= piv[a + 1] for a in range(len(piv) - 1))


r6 = 6
agree = 0
for trial in range(400):
    if trial % 2:
        g, _ = rand_dnf(r6, random.randint(1, 4), 3)
        order = random.sample(range(r6), r6)
    else:
        w = [random.random() for _ in range(r6)]
        g = threshold(r6, w, random.random() * sum(w))
        order = sorted(range(r6), key=lambda i: -w[i]) if trial % 4 else random.sample(range(r6), r6)
    a = is_chain(g, r6, order)
    b = all(prefix_property(g, r6, order, X) for X in range(1 << r6))
    assert a == b
    agree += a
print("T5a ok: for K = 1 the pointwise condition for all X is equivalent to (1) (400 cases, %d positive)" % agree)
for m in (3, 4):
    r = 2 * m
    g = [int(any(x >> (2 * j) & 3 == 3 for j in range(m))) for x in range(1 << r)]
    best = 0
    for order in itertools.permutations(range(r)):
        served = 0
        for S in range(1 << m):
            X = sum(1 << (2 * j + 1) for j in range(m) if S >> j & 1)
            served += prefix_property(g, r, order, X)
        best = max(best, served)
    assert best <= m + 1
    print("T5b ok: m = %d: a total order serves at most %d of the %d sets X_S (bound m + 1 = %d); K >= %.2f"
          % (m, best, 1 << m, m + 1, (1 << m) / (m + 1)))

# ---------------------------------------------------------------- T6
for _ in range(300):
    J = random.randint(2, 4)
    gs = [rand_dnf(r6, random.randint(1, 3), 3)[0] for _ in range(J)]
    phi, _ = rand_dnf(J, random.randint(1, 3), J)
    comp = [phi[sum(gs[l][x] << l for l in range(J))] for x in range(1 << r6)]
    for x in range(1 << r6):
        for i in range(r6):
            y = x | 1 << i
            assert comp[y] - comp[x] <= sum(gs[l][y] - gs[l][x] for l in range(J))
print("T6 ok: increment of a monotone composition <= sum of primitive increments (300 compositions)")

# ---------------------------------------------------------------- T7
r10 = 10
for _ in range(60):
    w = random.randint(1, 4)
    h, ts = rand_dnf(r10, random.randint(1, 8), w)
    Hp = [F(0)]
    for x in range(1 << r10):
        if h[x]:
            Hp = padd(Hp, pmul(ppow(P, pc(x)), ppow(Q, r10 - pc(x))))
    dH = pder(Hp)
    for p in (F(1, 8), F(3, 16), F(1, 4)):
        selpiv = F(0)
        for x in range(1 << r10):
            if h[x]:
                c = sum(1 for i in range(r10) if x >> i & 1 and not h[x ^ 1 << i])
                assert c <= w
                selpiv += p ** pc(x) * (1 - p) ** (r10 - pc(x)) * c
        assert p * peval(dH, p) == selpiv <= w * peval(Hp, p)
        assert peval(dH, p) <= 8 * w
print("T7a ok: p H'(p) = E[selected pivotal] <= w H(p), H' <= 8w on [1/8, 1/4] (60 random DNFs, r = 10)")
assert F(3, 16) - F(1, 32) >= F(1, 8) and F(3, 16) + F(1, 32) <= F(1, 4)


def binom_tail_ge(n, p, kk):
    """Pr[Bin(n, p) >= kk] with log-gamma terms."""
    lp, lq = math.log(p), math.log(1 - p)
    tot = 0.0
    for j in range(kk, n + 1):
        t = math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lp + (n - j) * lq
        if t < -60 and j > n * p:
            break
        tot += math.exp(t)
    return tot


for w in (1, 2, 3):
    r = (66 * w) ** 2
    thr = -(-3 * r // 16)
    lo = binom_tail_ge(r, 3 / 16 - 1 / (64 * w), thr)
    hi = binom_tail_ge(r, 3 / 16 + 1 / (64 * w), thr)
    hoeff = math.exp(-2 * r / (64 * w) ** 2)
    assert lo <= hoeff <= 1 / 8 and 1 - hi <= hoeff
    print("   w = %d, r = %d: E_p T = %.2e at p0 - 1/(64w), 1 - E_p T = %.2e at p0 + 1/(64w); Hoeffding %.4f <= 1/8"
          % (w, r, lo, 1 - hi, hoeff))
print("T7b ok: for w <= sqrt(r)/66 the gap is >= 1/4 - 1/8 on an interval of length 1/(64w); density 8: c = 1/64")
print("ALL TESTS PASSED")
