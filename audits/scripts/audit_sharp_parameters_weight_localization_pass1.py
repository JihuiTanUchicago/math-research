#!/usr/bin/env python3
"""Second AI audit, run 225: proofs/CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION_CHATGPT.md
Part A: parameter arithmetic of Section 1 (floating point, log domain) and the two paddings (exhaustive, small).
Part B: Lemma A (slice simulator of a general circuit, both polarities), Lemma B and the identity behind
        D lambda <= B, in exact arithmetic on cubes of dimension 4 to 6.
Standard library only.  Usage: python3 audits/scripts/audit_sharp_parameters_weight_localization_pass1.py
"""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb, log2, ceil, floor, lgamma

rnd = random.Random(2026121402)
pc = lambda x: bin(x).count("1")


# ------------------------------------------------------------------ Part A
def partA():
    print("A1 parameters (logs base 2; R = 2r, N taken as m^2/R^2, i.e. c_* = 1):")
    worst_gap = 0.0
    for e in (6, 8, 10, 14, 20, 30, 40, 50):       # double precision: 2L - log terms exact enough up to 2^50
        L = 2.0 ** e                     # L = log m
        U = log2(L)
        for hname, h in (("log U", max(2.0, log2(U))), ("U", U), ("U^(1/2)", U ** 0.5)):
            if h <= 1 or h > U:
                continue
            r = ceil(L * L * U * U * h)
            k0 = ceil(L * U)
            lr = log2(r)
            c = floor((k0 - 1) * log2(h) / (16 * lr))
            if c < 1:
                print(f"  L=2^{e} h={hname}: c = 0 (m not yet large enough)")
                continue
            # p^(-2c) = r^(4c/(k0-1)) <= h^(1/4)
            assert 4 * c / (k0 - 1) * lr <= log2(h) / 4 + 1e-9
            # (k0/r) * h^(1/4) * c log r <= (log h) h^(-3/4) / 16 * (1 + o(1))
            lhs = k0 / r * h ** 0.25 * c * lr
            rhs = log2(h) * h ** (-0.75) / 16
            assert lhs <= rhs * (1 + 4 / (L * U))
            # exponents of the two terms of the size bound, against L (log h)^2
            t1 = c * log2(h) / 2
            t2 = 2 * c * lr
            ratio = min(t1, t2) / (L * log2(h) ** 2)
            assert t1 <= t2            # log h <= log U <= log r
            # first moment: p^binom(k0,2) = r^(-k0) exactly (exponent (2/(k0-1)) k0 (k0-1)/2 = k0); the inequality
            # binom(r,k0) r^(-k0) <= 1/k0! is checked exactly on small integers below (floats cancel here)
            # budget: log N against log n - 4 loglog n - 4 logloglog n - 2 log h
            logm = L
            logn = 2 * logm - 1          # n = binom(m,2), up to o(1)
            logN = 2 * logm - 2 * log2(2 * r)
            gap = (logn - 4 * log2(logn) - 4 * log2(log2(logn)) - 2 * log2(h)) - logN
            worst_gap = max(worst_gap, abs(gap))
            print(f"  L=2^{e:<3} h={hname:<8} k0=2^{log2(k0):.1f} r=2^{lr:.1f} c=2^{log2(c):.1f} "
                  f"gamma-ratio lhs/h^(-1/2)={lhs / h ** -0.5:.3f} min-exponent/(L log^2 h)={ratio:.4f} "
                  f"budget gap={gap:+.3f}")
    print(f"A1: p^(-2c) <= h^(1/4), (k0/r) h^(1/4) c log r <= (log h) h^(-3/4)/16 (1+o(1)), binom(r,k0) r^(-k0) <= 1/k0! (exact, r < 40), "
          f"h^(c/2) <= r^(2c): OK; |budget gap| <= {worst_gap:.2f} (bounded: the constant C0)")
    for r_ in range(2, 40):
        for k0 in range(2, r_ + 1):
            assert Fr(comb(r_, k0), r_ ** k0) <= Fr(1, math.factorial(k0))
    # corollary: h = min(loglog m, 2^(d/4)) gives 2 log h <= d/2
    for d in (1.0, 5.0, 40.0):
        for U in (4.0, 50.0):
            h = min(U, 2 ** (d / 4))
            assert 2 * log2(h) <= d / 2 + 1e-12
    # paddings, exhaustive on small graphs
    def clique_number(nv, adj):
        best = 0
        for S in range(1 << nv):
            if pc(S) > best and all((adj[i] & S) == S & ~(1 << i) for i in range(nv) if S >> i & 1):
                best = pc(S)
        return best

    def pad(nv, adj, universal, isolates):
        tot = nv + universal + isolates
        adj2 = list(adj) + [0] * (universal + isolates)
        for u in range(nv, nv + universal):
            for v in range(nv + universal):
                if u != v:
                    adj2[u] |= 1 << v
                    adj2[v] |= 1 << u
        return tot, adj2
    cases = 0
    for r_, k0 in ((4, 2), (4, 3), (5, 2), (5, 3)):
        edges = list(itertools.combinations(range(r_), 2))
        for mask in range(1 << len(edges)):
            adj = [0] * r_
            for i, (u, v) in enumerate(edges):
                if mask >> i & 1:
                    adj[u] |= 1 << v; adj[v] |= 1 << u
            # inner padding: r - k0 universal vertices, k0 isolates: R = 2r vertices, target k = r
            tot, adj2 = pad(r_, adj, r_ - k0, k0)
            assert tot == 2 * r_
            assert (clique_number(r_, adj) >= k0) == (clique_number(tot, adj2) >= r_)
            cases += 1
    # outer padding: m vertices, target k, w in {2m, 2m+1}: m-k universal, w-2m+k isolates, target floor(w/2) = m
    for m_, k in ((4, 2), (4, 3)):
        edges = list(itertools.combinations(range(m_), 2))
        for w in (2 * m_, 2 * m_ + 1):
            for mask in range(1 << len(edges)):
                adj = [0] * m_
                for i, (u, v) in enumerate(edges):
                    if mask >> i & 1:
                        adj[u] |= 1 << v; adj[v] |= 1 << u
                tot, adj2 = pad(m_, adj, m_ - k, w - 2 * m_ + k)
                assert tot == w
                assert (clique_number(m_, adj) >= k) == (clique_number(tot, adj2) >= w // 2)
                cases += 1
    print(f"A2 paddings: inner (r-k0 universal, k0 isolated: 2r vertices, target r) and outer (m-k universal, "
          f"w-2m+k isolated, target floor(w/2)) preserve the answer on {cases} graphs")


# ------------------------------------------------------------------ Part B
def rand_circuit(n, size):
    """general circuit over AND, OR, NOT; gates refer to inputs 0..n-1 or earlier gates n, n+1, ..."""
    gates = []
    for g in range(size):
        op = rnd.choice(("AND", "OR", "NOT"))
        a = rnd.randrange(n + g)
        b = rnd.randrange(n + g)
        gates.append((op, a, b))
    return gates


def eval_circuit(n, gates, x):
    val = [(x >> i) & 1 for i in range(n)]
    for op, a, b in gates:
        val.append(val[a] & val[b] if op == "AND" else val[a] | val[b] if op == "OR" else 1 - val[a])
    return val[-1]


def slice_simulators(n, gates, w, x):
    """dual-rail AND/OR simulation; NOT x_i replaced by the monotone threshold [sum_{j != i} x_j >= w].
    Returns (H+, H-) evaluated at x.  Monotone in x by construction."""
    pos = [(x >> i) & 1 for i in range(n)]
    neg = [int(pc(x & ~(1 << i)) >= w) for i in range(n)]
    for op, a, b in gates:
        if op == "AND":
            pos.append(pos[a] & pos[b]); neg.append(neg[a] | neg[b])
        elif op == "OR":
            pos.append(pos[a] | pos[b]); neg.append(neg[a] & neg[b])
        else:
            pos.append(neg[a]); neg.append(pos[a])
    return pos[-1], neg[-1]


def rand_upset(n, density=0.3):
    gens = [x for x in range(1, 1 << n) if rnd.random() < density / 2] or [rnd.randrange(1, 1 << n)]
    return [int(any(x & g == g for g in gens)) for x in range(1 << n)]


def partB():
    # B1: Lemma A, identities for arbitrary signed mu and a circuit that is correct only on the support
    total = 0
    for n in (4, 5):
        pts = list(range(1 << n))
        for _ in range(150):
            f = rand_upset(n)
            gates = rand_circuit(n, rnd.randint(3, 12))
            C = [eval_circuit(n, gates, x) for x in pts]
            w = rnd.randint(0, n)
            sim = [slice_simulators(n, gates, w, x) for x in pts]
            # monotone, and exact on the slice
            for x in pts:
                for i in range(n):
                    y = x | (1 << i)
                    assert sim[x][0] <= sim[y][0] and sim[x][1] <= sim[y][1]
                if pc(x) == w:
                    assert sim[x] == (C[x], 1 - C[x])
            # signed measure of total mass zero whose weight-w support lies where C = f
            mu = {}
            for _j in range(8):
                x = rnd.choice(pts)
                if pc(x) == w and C[x] != f[x]:
                    continue
                mu[x] = mu.get(x, 0) + Fr(rnd.randint(-5, 5), 3)
            mu[0] = mu.get(0, 0) - sum(mu.values())        # normalisation at 0 (if w = 0 the point 0 must be good)
            if w == 0 and C[0] != f[0]:
                continue
            a = [-sum(q for x, q in mu.items() if pc(x) >= j) for j in range(n + 2)]
            assert a[0] == 0 and a[n + 1] == 0
            qw = sum(q * f[x] for x, q in mu.items() if pc(x) == w)
            Gp = lambda x: int(pc(x) >= w + 1 or (pc(x) >= w and sim[x][0]))
            Gm = lambda x: int(pc(x) >= w + 1 or (pc(x) >= w and sim[x][1]))
            assert sum(q * Gp(x) for x, q in mu.items()) == qw - a[w + 1]
            assert sum(q * Gm(x) for x, q in mu.items()) == -qw - a[w]
            assert -sum(q * pc(x) for x, q in mu.items()) == sum(a[1:n + 1])       # B = sum a_j
            total += 1
    print(f"B1 Lemma A: slice simulators H+, H- monotone and exact on the slice; <mu,G+> = q_w - a_(w+1), "
          f"<mu,G-> = -q_w - a_w, B = sum a_j: OK on {total} exact cases (n = 4, 5, random circuits with NOT gates, "
          f"circuit wrong off the support)")

    # B2: feasible measures (convex combinations of delta_x - delta_y, x <= y): Lemma A bounds for an ARBITRARY
    #     Boolean F on each layer, the bound (n+1)/2, Lemma B and D lambda <= B
    tot2 = 0
    for n in (4, 5, 6):
        pts = list(range(1 << n))
        for _ in range(150):
            mu = {}
            m = rnd.randint(1, 5)
            wts = [rnd.randint(1, 4) for _ in range(m)]
            for wt in wts:
                x = rnd.choice(pts)
                y = x | rnd.choice(pts)
                mu[x] = mu.get(x, 0) + Fr(wt, sum(wts))
                mu[y] = mu.get(y, 0) - Fr(wt, sum(wts))
            a = [-sum(q for x, q in mu.items() if pc(x) >= j) for j in range(n + 2)]
            assert all(0 <= aj <= 1 for aj in a)
            B = sum(a[1:n + 1])
            Fgen = [rnd.randint(0, 1) for _ in pts]                 # arbitrary, not monotone
            q = [sum(v * Fgen[x] for x, v in mu.items() if pc(x) == w) for w in range(n + 1)]
            for w in range(n + 1):
                assert max(-a[w], a[w + 1] - 1) <= q[w] <= min(a[w + 1], 1 - a[w])
            assert sum(q) <= Fr(n + 1, 2)
            f = rand_upset(n)
            qf = [sum(v * f[x] for x, v in mu.items() if pc(x) == w) for w in range(n + 1)]
            lam = sum(qf)
            for D in range(1, n + 2):
                acc = Fr(0)
                used = []
                for rho in range(D):
                    # right ends b with b + 1 = rho (mod D), 1 <= b + 1 <= n, and the last interval ending at n
                    ends = [j - 1 for j in range(1, n + 1) if j % D == rho] + [n]
                    lo = 0
                    for b in ends:
                        assert b - lo + 1 <= D
                        strip = sum(v * (1 if pc(x) > b else f[x] if pc(x) >= lo else 0) for x, v in mu.items())
                        s_q = sum(qf[lo:b + 1])
                        assert strip == -a[b + 1] + s_q                     # Lemma B identity
                        assert a[b + 1] - 1 <= s_q <= a[b + 1]              # feasible mu
                        acc += a[b + 1]
                        used.append(b + 1)
                        lo = b + 1
                assert sorted(u for u in used if u <= n) == list(range(1, n + 1))   # each boundary once
                assert acc == B and D * lam <= B <= n
            tot2 += 1
    print(f"B2 feasible measures: Lemma A bounds for arbitrary Boolean F on every layer, sum q_w <= (n+1)/2, "
          f"Lemma B identity and bounds, each boundary used once over the D partitions, D lambda <= B <= n for "
          f"all 1 <= D <= n+1: OK on {tot2} exact cases (n = 4, 5, 6)")

    # B3: complement dual keeps the drift
    n = 5
    for _ in range(100):
        P = [(rnd.randrange(1 << n), Fr(1, 3)) for _ in range(3)]
        N = [(rnd.randrange(1 << n), Fr(1, 3)) for _ in range(3)]
        full = (1 << n) - 1
        drift = sum(q * pc(x) for x, q in N) - sum(q * pc(x) for x, q in P)
        drift_dual = sum(q * pc(full ^ x) for x, q in P) - sum(q * pc(full ^ x) for x, q in N)
        assert drift == drift_dual
    print("B3 complement dual: negative-minus-positive mean weight is unchanged: OK")


partA()
partB()
print("all tests passed")
