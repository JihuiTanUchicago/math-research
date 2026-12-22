#!/usr/bin/env python3
# Second AI audit, run 361.  Auditor Lemma CC (constant-clique bound, ingredient (i) of Section 192 of
# proofs/MILESTONE_B_FILTERS_CLAUDE.md), exhaustive exact test on n = 5 vertices (1024 graphs).
#   For ANY Boolean m on graphs, W ~ G(n, p), V a uniform i-set independent of W, r = C(i, 2):
#     Pr[m(W + E(V)) != m(W)] <= (1 + p^-1 + ... + p^-(r-1)) I(m) / N,   I(m) = sum_e Pr[e pivotal at W].
# Also the two steps of the proof: (S1) E g(W u F) <= p^-|F| E g(W) for g >= 0, and the chain over the pairs of V.
import random, itertools
from fractions import Fraction as F
n = 5
pairs = list(itertools.combinations(range(n), 2)); N = len(pairs); idx = {e: t for t, e in enumerate(pairs)}
def emask(V): return sum(1 << idx[e] for e in itertools.combinations(sorted(V), 2))
def weight(g, p):
    c = bin(g).count("1"); return p ** c * (1 - p) ** (N - c)
def rand_monotone(rng):
    gens = [sum(1 << t for t in rng.sample(range(N), rng.randint(2, 7))) for _ in range(rng.randint(1, 5))]
    return [int(any(g & x == x for x in gens)) for g in range(1 << N)]
def rand_any(rng):
    return [rng.randint(0, 1) for _ in range(1 << N)]
def special():
    out = []
    # contains a triangle; contains K4; edge majority; max degree >= 3
    tri = [emask(V) for V in itertools.combinations(range(n), 3)]
    k4 = [emask(V) for V in itertools.combinations(range(n), 4)]
    out.append(("contains K3", [int(any(g & x == x for x in tri)) for g in range(1 << N)]))
    out.append(("contains K4", [int(any(g & x == x for x in k4)) for g in range(1 << N)]))
    out.append(("edges >= 5", [int(bin(g).count("1") >= 5) for g in range(1 << N)]))
    star = [sum(1 << idx[tuple(sorted((v, u)))] for u in range(n) if u != v) for v in range(n)]
    out.append(("max degree >= 3", [int(any(bin(g & s).count("1") >= 3 for s in star)) for g in range(1 << N)]))
    return out
rng = random.Random(361)
fam = special() + [("monotone", rand_monotone(rng)) for _ in range(60)] + [("arbitrary", rand_any(rng)) for _ in range(40)]
worst = {}; viol = 0; tests = 0; s1viol = 0
for p in [F(1, 2), F(1, 3), F(3, 5)]:
    W = [weight(g, p) for g in range(1 << N)]
    for name, m in fam:
        piv = [sum(W[g] for g in range(1 << N) if m[g | (1 << t)] != m[g & ~(1 << t)]) for t in range(N)]
        I = sum(piv)
        for i in [2, 3, 4, 5]:
            r = i * (i - 1) // 2
            lhs = F(0); cnt = 0
            for V in itertools.combinations(range(n), i):
                M = emask(V); cnt += 1
                lhs += sum(W[g] for g in range(1 << N) if m[g | M] != m[g])
            lhs /= cnt
            bound = sum(p ** (-j) for j in range(r)) * I / N
            tests += 1
            if lhs > bound: viol += 1; print("VIOLATION", name, p, i, lhs, bound)
            if I > 0:
                key = (name if name not in ("monotone", "arbitrary") else name, i)
                worst[key] = max(worst.get(key, 0), float(lhs / bound))
        # step (S1) on a few F: g = indicator that pair t is pivotal
        for _ in range(3):
            t = rng.randrange(N)
            Fm = sum(1 << u for u in rng.sample([u for u in range(N) if u != t], rng.randint(1, 4)))
            g = [int(m[x | (1 << t)] != m[x & ~(1 << t)]) for x in range(1 << N)]
            a = sum(W[x] * g[x | Fm] for x in range(1 << N)); b = p ** (-bin(Fm).count("1")) * sum(W[x] * g[x] for x in range(1 << N))
            if a > b: s1viol += 1
print("tests", tests, "violations", viol, "violations of step S1", s1viol)
for key in sorted(worst): print("  max lhs / bound", key, f"{worst[key]:.3f}")
# control: the bound WITHOUT the factors p^-j (r I / N) must fail somewhere, otherwise the test has no teeth
p = F(1, 3); W = [weight(g, p) for g in range(1 << N)]; bad = 0
for name, m in fam:
    piv = sum(sum(W[g] for g in range(1 << N) if m[g | (1 << t)] != m[g & ~(1 << t)]) for t in range(N))
    for i in [3, 4, 5]:
        r = i * (i - 1) // 2
        lhs = sum(sum(W[g] for g in range(1 << N) if m[g | emask(V)] != m[g]) for V in itertools.combinations(range(n), i)) / len(list(itertools.combinations(range(n), i)))
        if lhs > (1 - p) * r * piv / N: bad += 1
print("control: instances where the bound (1 - p) r I / N (no factors p^-j) fails at p = 1/3:", bad)
