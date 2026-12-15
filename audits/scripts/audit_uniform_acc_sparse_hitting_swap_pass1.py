#!/usr/bin/env python3
"""Second AI audit, run 260: proofs/UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md
(ChatGPT round 71).  Standard library only.
W1 Theorem A, A1 => A2: heavy set under adversarial factor-two estimates.
W2 Theorem A, A2 => A3: seed-slot allocation with ADVERSARIAL estimates (for every target leaf the estimates are
   pushed against it along its path), R = 4(n+1)|H| exactly; control with R = |H|; the inequality R >= 4(n+1)C
   with the actual R = 2^(n - ceil(k log2 n)) and C = 2^n / n^(k+3).
W3 Theorem B: prefix selection with perturbed estimates; the precision control F = NOT(prefix u).
W4 Theorem C step 2: signature classes, pairing, constancy of every global literal MOD gate on every fiber
   (exhaustive), fiber probabilities; control (pairing across classes); reservoir inequalities.
W5 Theorem C step 3: k0-wise independence of the polynomial mask over F_16 (exhaustive over seeds) and
   Pr[|S cap J| >= k0] <= binom(|S|, k0) rho^k0; control with a polynomial of degree k0 - 2.
W6 Theorem C steps 2 to 4 on a toy circuit: on a fiber, after the mask, every small-support exceptional gate
   depends only on the free orientation bits inside its support; the point-mass product.
W7 Asymptotic thresholds with constants 1.
"""
import random, itertools, math
from fractions import Fraction as Fr
rng = random.Random(7261)

def w1():
    for trial in range(300):
        n = rng.randint(4, 8); T = 12                      # random tape length
        counts = {}
        for _ in range(rng.randint(1, 40)):
            y = rng.randrange(2 ** n); counts[y] = counts.get(y, 0) + rng.choice([1, 1, 2, 5, 50, 400])
        tot = sum(counts.values()); scale = 2 ** T
        if tot > scale: continue
        a = Fr(rng.choice([8, 16, 64, 200]), scale)       # threshold n^(k+3) / 2^n, any value
        for adv in (Fr(1, 2), Fr(2), None):
            H = []
            for y, c in counts.items():
                p = Fr(c, scale); f = adv if adv else Fr(rng.randint(50, 200), 100)
                if p * f >= a / 2: H.append(y)
            assert all(y in H for y, c in counts.items() if Fr(c, scale) >= a)
            assert all(Fr(counts[y], scale) >= a / 4 for y in H) and len(H) <= 4 / a
    print("W1 heavy set: every point of mass >= a is in H, every member has mass >= a/4, |H| <= 4/a (300 distributions, adversarial factor 2)")

def alloc(n, H, R, target, eps, adversarial=True):
    """slots received by the leaf `target`; estimates pushed against the target along its path."""
    def cnt(prefix, depth): return sum(1 for y in H if y >> (n - depth) == prefix)
    L = R; prefix = 0
    for depth in range(n):
        bit = (target >> (n - depth - 1)) & 1
        c = [cnt(prefix * 2, depth + 1), cnt(prefix * 2 + 1, depth + 1)]
        if adversarial: e = [c[i] * (1 - eps) if i == bit else c[i] * (1 + eps) for i in (0, 1)]
        else: e = [c[i] * (1 + eps * Fr(rng.randint(-100, 100), 100)) for i in (0, 1)]
        if e[0] == 0: l0 = 0
        elif e[1] == 0: l0 = L
        else: l0 = (L * e[0]) // (e[0] + e[1])
        L = l0 if bit == 0 else L - l0
        prefix = prefix * 2 + bit
    return L

def w2():
    leaves = 0; minslots = None; lost = 0; ctrl = 0
    for n in range(3, 11):
        eps = Fr(1, 10 * n)
        for _ in range(25):
            H = rng.sample(range(2 ** n), rng.randint(1, min(2 ** n, 40)))
            if rng.random() < 0.3:                                 # clustered sets: long unbalanced paths
                H = list({(rng.randrange(2 ** n) & ~((1 << rng.randint(1, n)) - 1)) | rng.randrange(4) for _ in range(30)})
                H = [y for y in H if y < 2 ** n]
            R = 4 * (n + 1) * len(H)
            for y in H:
                s = alloc(n, H, R, y, eps); leaves += 1
                assert s >= 1; minslots = s if minslots is None else min(minslots, s)
                bound = Fr(R) * (1 - 2 * eps) ** n / len(H) - n
                assert s >= bound
                ctrl += 1
                if alloc(n, H, len(H), y, eps) < 1: lost += 1
    thr = {}
    for k in (1, 2, 5):
        n0 = None
        for n in range(2, 200):
            R = 2 ** (n - math.ceil(k * math.log2(n))); C = Fr(2 ** n, n ** (k + 3))
            ok = R >= 4 * (n + 1) * C
            if not ok: n0 = n
        thr[k] = n0 + 1 if n0 else 2
    assert all(Fr(1 - Fr(1, 5 * n)) ** n >= Fr(1, 2) for n in range(1, 60))
    print("W2 slot allocation, adversarial estimates:", leaves, "leaves, each keeps >= 1 slot (min", minslots,
          ") and >= R(1-2eps)^n/C - n; control with R = |H|:", lost, "of", ctrl, "leaves lose their slot;",
          "R >= 4(n+1)C holds for all n >=", thr, "(k: n)")

def w3():
    ok = 0
    for trial in range(200):
        n = 12; k = 1; ell = math.ceil(k * math.log2(n)); N = 2 ** n
        F = [1 if rng.random() < 0.72 else 0 for _ in range(N)]
        if sum(F) * 3 < 2 * N: continue
        E = F[:]; nerr = N // n ** (k + 3)                 # at most N / n^(k+3) errors, placed adversarially below
        cyl = lambda u: range(u << (n - ell), (u + 1) << (n - ell))
        # adversary: make E positive on F-negative points of the cylinder that would be selected (few errors only)
        est = {u: sum(E[x] for x in cyl(u)) * (1 + Fr(rng.randint(-10, 10), 100)) for u in range(2 ** ell)}
        u = max(est, key=est.get)
        negs = [x for x in cyl(u) if not F[x]][:nerr]
        for x in negs: E[x] = 1
        est = {v: sum(E[x] for x in cyl(v)) * (1 + Fr(rng.randint(-10, 10), 100)) for v in range(2 ** ell)}
        u = max(est, key=est.get)
        dens = Fr(sum(E[x] for x in cyl(u)), 2 ** (n - ell))
        assert dens >= Fr(1, 3) and any(E[x] and F[x] for x in cyl(u)); ok += 1
    n = 12; ell = 4; N = 2 ** n; u = 0                     # E = 1, selected prefix u, F = NOT(prefix u)
    F = [0 if x >> (n - ell) == u else 1 for x in range(N)]
    assert Fr(sum(F), N) == 1 - Fr(1, 2 ** ell) and not any(F[x] for x in range(u << (n - ell), (u + 1) << (n - ell)))
    print("W3 Theorem B:", ok, "instances, the selected cylinder has E-density >= 1/3 and contains a true positive;",
          "control: E = 1, F = NOT(prefix u) has disagreement 2^-ell =", Fr(1, 2 ** ell), "and the whole cylinder is rejected")

def w4():
    fib = 0; gates_checked = 0; ctrl = 0; ctrl_n = 0
    for trial in range(60):
        n = rng.choice([8, 10, 12]); nclass = rng.randint(1, 4)
        cls = [rng.randrange(nclass) for _ in range(n)]
        gates = []
        for _ in range(rng.randint(1, 6)):
            m = rng.choice([3, 5, 6]); pat = {c: (rng.randint(0, 1), rng.randint(0, 1)) for c in range(nclass)}
            const = rng.randrange(m); acc = set(rng.sample(range(m), rng.randint(1, m - 1)))
            gates.append((m, [pat[cls[i]] for i in range(n)], const, acc))
        def val(g, x):
            m, mem, const, acc = g
            return ((const + sum(mem[i][0] * x[i] + mem[i][1] * (1 - x[i]) for i in range(n))) % m) in acc
        sig = [tuple(g[1][i] for g in gates) for i in range(n)]
        classes = {}
        for i in range(n): classes.setdefault(sig[i], []).append(i)
        pairs = []
        for c in classes.values(): pairs += [(c[2 * j], c[2 * j + 1]) for j in range(len(c) // 2)]
        q = len(classes); assert 2 * len(pairs) >= n - q
        fibers = {}
        for x in itertools.product((0, 1), repeat=n):
            key = list(x)
            for (i, j) in pairs:
                if x[i] != x[j]: key[i] = key[j] = 2
            fibers.setdefault(tuple(key), []).append(x)
        for key, pts in fibers.items():
            Lm = sum(1 for (i, j) in pairs if key[i] == 2)
            assert len(pts) == 2 ** Lm                           # probability 2^(L - n)
            for g in gates:
                assert len({val(g, x) for x in pts}) == 1; gates_checked += 1
            fib += 1
        if q >= 2:                                               # control: pair two variables of different classes
            ks = list(classes); i, j = classes[ks[0]][0], classes[ks[1]][0]; ctrl_n += 1
            bad = False
            for x in itertools.product((0, 1), repeat=n):
                if x[i] != x[j]:
                    y = list(x); y[i], y[j] = x[j], x[i]
                    if any(val(g, x) != val(g, y) for g in gates): bad = True; break
            ctrl += bad
    for g in range(1, 8):
        n = 2 ** (2 * g + 2); assert 4 ** g <= n
    print("W4 swap fibers:", fib, "fibers,", gates_checked, "gate-fiber pairs: every global literal MOD gate (moduli 3, 5, 6,",
          "positive and negative literals, constants) is constant on its fiber; fiber size 2^L; pairs >= (n - q)/2;",
          "control: swapping across classes changes a gate in", ctrl, "of", ctrl_n, "cases")

def gf16_mul(a, b):
    r = 0
    for i in range(4):
        if (b >> i) & 1: r ^= a << i
    for i in (6, 5, 4):
        if (r >> i) & 1: r ^= 0b10011 << (i - 4)
    return r
def pe(coef, x):
    r = 0
    for c in reversed(coef): r = gf16_mul(r, x) ^ c
    return r

def w5():
    q = 16; k0 = 3; thr = 4; rho = Fr(thr, q); labels = list(range(1, 11)); res = []
    for ncoef, label in ((k0, "degree k0 - 1"), (k0 - 1, "control: degree k0 - 2")):
        seeds = list(itertools.product(range(q), repeat=ncoef))
        masks = [frozenset(v for v in labels if pe(c, v) < thr) for c in seeds]
        indep = all(Fr(sum(1 for J in masks if set(T) <= J), len(masks)) == rho ** k0 for T in itertools.combinations(labels, k0))
        worst = Fr(0)
        for S in (labels[:5], labels[2:9], labels):
            pr = Fr(sum(1 for J in masks if len(J & set(S)) >= k0), len(masks))
            worst = max(worst, pr / (math.comb(len(S), k0) * rho ** k0))
        mean = Fr(sum(len(J) for J in masks), len(masks)); var = Fr(sum(len(J) ** 2 for J in masks), len(masks)) - mean ** 2
        res.append((label, "Pr[T in J] = rho^k0 for all triples: %s" % indep, "max Pr[|S cap J| >= k0] / bound = %.3f" % worst,
                    "variance <= mean: %s" % (var <= mean)))
    print("W5 polynomial mask over F_16, k0 = 3, rho = 1/4:")
    for r in res: print("   ", r)

def w6():
    checks = 0
    for trial in range(40):
        n = 12; cls = [i % 2 for i in range(n)]                    # two signature classes
        glob = [(3, {0: (1, 0), 1: (0, 1)}, rng.randrange(3)), (5, {0: (1, 1), 1: (1, 0)}, rng.randrange(5))]
        small = []
        for _ in range(5):
            S = rng.sample(range(n), 4); m = rng.choice([3, 5])
            tt = {x: rng.randint(0, 1) for x in itertools.product((0, 1), repeat=4)}   # arbitrary internal computation
            small.append((S, tt))
        def gval(g, x):
            m, pat, const = g
            return (const + sum(pat[cls[i]][0] * x[i] + pat[cls[i]][1] * (1 - x[i]) for i in range(n))) % m
        top = {k: rng.randint(0, 1) for k in itertools.product(range(3), range(5), *[(0, 1)] * 5)}
        F = lambda x: top[(gval(glob[0], x), gval(glob[1], x)) + tuple(tt[tuple(x[i] for i in S)] for S, tt in small)]
        pairs = [(i, i + 2) for i in range(0, n, 4)] + [(i + 1, i + 3) for i in range(0, n, 4)]
        x0 = [rng.randint(0, 1) for _ in range(n)]
        mixed = [(i, j) for (i, j) in pairs if x0[i] != x0[j]]
        if len(mixed) < 2: continue
        Jn = rng.randint(1, len(mixed)); J = rng.sample(mixed, Jn)
        def point(orient):                                          # orientation bits of the pairs in J
            x = x0[:]
            for (i, j), o in zip(J, orient): x[i], x[j] = o, 1 - o
            return x
        pts = [point(o) for o in itertools.product((0, 1), repeat=Jn)]
        assert len({(gval(glob[0], x), gval(glob[1], x)) for x in pts}) == 1
        for S, tt in small:
            dep = [idx for idx, (i, j) in enumerate(J) if i in S or j in S]
            seen = {}
            for o in itertools.product((0, 1), repeat=Jn):
                x = point(o); key = tuple(o[d] for d in dep); v = tt[tuple(x[i] for i in S)]
                assert seen.setdefault(key, v) == v
            assert len(dep) <= len(S); checks += 1
        L = len(mixed); u = Jn; su = math.isqrt(u)
        assert Fr(1, 2 ** (n - L)) * Fr(1, 2 ** (L - u)) * Fr(1, 2 ** (u - su)) == Fr(2 ** su, 2 ** n)
    print("W6 toy circuits:", checks, "small-support gates: on a fiber with the mask fixed each depends only on the free",
          "orientation bits meeting its support (at most |support| of them); global gates constant; mass product = 2^(-n + floor(sqrt u)) before the mask seed")

def w7():
    res = []
    for delta, beta, b, k in ((0.5, 0.25, 2, 1), (0.9, 0.5, 2, 1), (0.5, 0.25, 5, 5)):
        x = 4
        while True:
            k0 = x; a = 2 * x + 1
            sq = math.floor(math.sqrt(2 ** (delta * x / 2) / 2))             # u >= n^(delta/2) / 2
            lg_union = b * x + k0 * (math.log2(4 / beta) - delta * x / 2) - math.log2(math.factorial(k0))
            if sq - a * k0 >= k * x and lg_union < 0: break
            x += 1
        res.append("delta = %s, beta = %s, b = %d, k = %d: log2 n >= %d" % (delta, beta, b, k, x))
    print("W7 thresholds (constants 1) for floor(sqrt u) - a k0 >= k log2 n and the union bound < 1:", "; ".join(res))

w1(); w2(); w3(); w4(); w5(); w6(); w7()
