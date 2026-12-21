"""Audit run 350 (pass 2 of checklist row 26c-5zd): second reading of the AUDITOR lemmas of
runs 68, 69 that carry R267 / R268 (proofs/MILESTONE_B_FILTERS_CLAUDE.md, 'Auditor revision
(run 68)' item 4 = Lemma GR-ind, 'Auditor revision (run 69)' item 4 = Lemma KC closed form,
Theorem CC').  Written from the statements; audit_r1161_r1167_clique_witness.py and
audit_r1168_r1175_host_domination.py were not read.

modes:
  gr    Lemma GR-ind: Step 1 shift identity in exact rationals and Step 2 pointwise bound
        W(S') <= 2 + K + sum_v d_v 1[D_v and E_v], for ALL graphs on <= 5 vertices (6 with 'gr6')
        and ALL subsets S', alpha in {3/10, 1/2, 4/5}
  kc    Lemma KC: C_r from the definition against the closed form, max at r = q - 1, < (1+alpha)/alpha
  cc    Theorem CC': step (i) superadditivity on random X subset Z (K3, K4, K5 counts),
        weights (c), Chernoff constant, density-shift inequality for random monotone F
"""
import sys, itertools, random
from fractions import Fraction as Fr
from math import comb, ceil, exp, log, e as E

def graphs(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        adj = [0] * n
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1:
                adj[a] |= 1 << b; adj[b] |= 1 << a
        yield adj

def gr(nmax):
    pc = lambda x: bin(x).count("1")
    for n in range(2, nmax + 1):
        ng = 0; viol2 = 0; viol1 = 0; worst = Fr(0)
        for adj in graphs(n):
            ng += 1
            d = [pc(a) for a in adj]
            full = (1 << n) - 1
            eS = [0] * (1 << n); cut = [0] * (1 << n)
            for S in range(1 << n):
                ee = 0; cc = 0
                for v in range(n):
                    if S >> v & 1:
                        ee += pc(adj[v] & S); cc += pc(adj[v] & ~S & full)
                eS[S] = ee // 2; cut[S] = cc
            for alpha in (Fr(3, 10), Fr(1, 2), Fr(4, 5)):
                K = ceil(2 / (1 - alpha))
                lhs = Fr(0); rhs = Fr(0)
                for S in range(1 << n):
                    k = pc(S); P = alpha**k * (1 - alpha)**(n - k)
                    lhs += P * Fr(eS[S], 1 + cut[S])
                    T = cut[S]; W = Fr(0); extra = 0
                    for v in range(n):
                        if not S >> v & 1:
                            c = pc(adj[v] & S); o = d[v] - c
                            W += Fr(c, 1 + T - c + o)
                            if 2 * c > T and o * K < d[v]:
                                extra += d[v]
                    if W > 2 + K + extra: viol2 += 1
                    rhs += P * W
                if lhs != alpha / (2 * (1 - alpha)) * rhs: viol1 += 1
                if alpha == Fr(1, 2) and lhs > worst: worst = lhs
        print("gr: n = %d: %d graphs x 3 alpha: Step 1 identity violations %d, Step 2 violations %d; "
              "max E[e/(1+cut)] at alpha = 1/2: %.4f" % (n, ng, viol1, viol2, float(worst)))

def kc():
    def C(q, r, a):
        x = (1 - a) / q
        wgs = a * (1 - a); wss = (1 - a)**2 * (1 - 1 / q) / 2
        # everything divided by x^r (exact integer ratios; x^r underflows for large q)
        G = float(comb(q, r))
        gs = float(comb(q - 1, r))
        ss = comb(q - 2, r) + a * comb(q - 2, r - 1) / x
        return (wgs + wss) / (wgs * gs / G + wss * (ss / G))
    print("kc: table max_r C_r:")
    for q in (4, 10, 30):
        print("   q = %2d: " % q + ", ".join("%.2f" % max(C(q, r, a) for r in range(1, q)) for a in (0.5, 0.6, 0.8, 0.95)))
    bad = 0; n = 0; sup = 0
    for q in list(range(2, 60)) + [80, 120, 150]:  # q = 2: only r = 1
        for a in [0.5 + 0.49 * i / 20 for i in range(21)] + [0.05, 0.2, 0.35]:
            vals = [C(q, r, a) for r in range(1, q)]
            closed = ((1 + a) * q - (1 - a)) / (a * (q + 1))
            n += 1
            if abs(vals[-1] - closed) > 1e-9 * closed or max(vals) > vals[-1] * (1 + 1e-12) or closed >= (1 + a) / a:
                bad += 1
            if a >= 0.5: sup = max(sup, max(vals))
    print("kc: %d (q, alpha) cells (q <= 150, alpha from 0.05 to 0.99): closed form, 'max at r = q - 1' and "
          "'< (1 + alpha)/alpha' fail in %d; sup over alpha >= 1/2: %.4f (< 3)" % (n, bad, sup))

def cliques_count(adj, n, size):
    cnt = 0
    def rec(cand, depth):
        nonlocal cnt
        if depth == size: cnt += 1; return
        while cand:
            v = cand.bit_length() - 1; cand &= ~(1 << v)
            rec(cand & adj[v], depth + 1)
    rec((1 << n) - 1, 0)
    return cnt

def cc():
    random.seed(350)
    n = 9; pairs = list(itertools.combinations(range(n), 2)); fails = 0; tests = 0; strict = 0
    for trial in range(1500):
        px = random.choice((0.3, 0.5, 0.7)); ps = random.choice((0.1, 0.3, 0.6))
        X = [0] * n; Zl = []
        for (a, b) in pairs:
            if random.random() < px: X[a] |= 1 << b; X[b] |= 1 << a
            elif random.random() < ps: Zl.append((a, b))
        Z = X[:]
        for (a, b) in Zl: Z[a] |= 1 << b; Z[b] |= 1 << a
        for size in (3, 4, 5):
            base = cliques_count(X, n, size); gain = 0
            for (a, b) in Zl:
                Xj = X[:]; Xj[a] |= 1 << b; Xj[b] |= 1 << a
                gain += cliques_count(Xj, n, size) - base
            tot = cliques_count(Z, n, size) - base
            tests += 1
            if tot < gain: fails += 1
            if tot > gain: strict += 1
    print("cc: step (i) N(Z) - N(X) >= sum_j Delta_j(X): %d tests (9 vertices, K3, K4, K5), %d failures, strict in %d" % (tests, fails, strict))
    bad = 0; cells = 0
    for q in range(2, 200):
        for i in range(1, 100):
            a = i / 100
            wgs = a * (1 - a); wss = (1 - a)**2 * (1 - 1 / q) / 2; H = wgs + wss
            cells += 1
            if wgs / H < a - 1e-12 or wss / H < (1 - a) / 4 - 1e-12: bad += 1
            if a >= 1 / 3 and wss > wgs + 1e-12: bad += 1
    print("cc: weights w_gs/|H| >= alpha, w_ss/|H| >= (1 - alpha)/4, w_ss <= w_gs (alpha >= 1/3): %d cells, %d failures" % (cells, bad))
    print("cc: Chernoff constant K (1 - alpha)/(256 e) with K = 700/(1 - alpha): %.4f (needs >= 1); K/16 >= e needs K >= %.1f" % (700 / (256 * E), 16 * E))
    bad = 0; worst = 0.0
    for trial in range(4000):
        p0 = random.uniform(0.02, 0.8); p1 = random.uniform(p0 + 0.01, 0.99); th = random.uniform(0.0, 0.9)
        # random monotone step function F on [0, 1] with values in [0, 1]
        cuts = sorted(random.random() for _ in range(random.randint(1, 5)))
        hs = sorted(random.random() for _ in cuts)
        if random.random() < 0.3: cuts = [random.uniform(p1 - 0.02, min(1, p1 + 0.05))]; hs = [1.0]
        def F(u):
            v = 0.0
            for c, h in zip(cuts, hs):
                if u >= c: v = h
            return v
        N = 4000; s = 0.0
        for i in range(N):
            p = p0 + (p1 - p0) * (i + 0.5) / N
            s += F(p + (1 - p) * th) - F(p)
        val = s * (p1 - p0) / N
        bound = th * (1 - p0) / (1 - th)
        worst = max(worst, val / bound if bound > 0 else 0)
        if val > bound + 2e-3: bad += 1
    print("cc: density shift int_{p0}^{p1} [F(p + (1-p) theta) - F(p)] dp <= theta (1 - p0)/(1 - theta): 4000 random monotone F, "
          "%d violations, max ratio %.3f" % (bad, worst))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("gr", "all"): gr(5)
    if mode == "gr6": gr(6)
    if mode in ("kc", "all"): kc()
    if mode in ("cc", "all"): cc()
