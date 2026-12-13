#!/usr/bin/env python3
"""Audit run 198 (pass 30 on STATUS_ROUTE_B_CLAUDE.md, rounds 1365 to 1384).
Independent recomputation of the table of Lemma RO (R419, Section 238 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md): Shapley charges on balanced alternating
AND/OR trees (bottom level AND) with independent leaves at q* = (sqrt5-1)/2.
The author's script experiments/s41/r1377_tree.py was not read.
Parts:
 A. validation: Owen integral formula against the Shapley value by subsets
    (definition of Section 235.2/237) at d = 2, 3 with random a;
 B. table of Section 238 (d = 2..10; fractions 1, 0.5, 0.25; random signal sets);
 C. auditor's lemma of run 98 (interaction weight <= 2, W_j <= 3) on these trees;
 D. adversarial signal sets, first order: exhaustive at d = 2, 3, 4; structured at d >= 5.
Python 3 standard library only.  Run time about 1 minute.
"""
import math, random, itertools, sys

QS = (math.sqrt(5) - 1) / 2

def gl_nodes(n):
    xs, ws = [], []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < 1e-15:
                break
        xs.append(0.5 * (x + 1)); ws.append(1.0 / ((1 - x * x) * dp * dp))
    return xs, ws

def is_and(h):          # gate at height h (1 = bottom) : AND for odd h
    return h % 2 == 1

def evaluate(x):
    """x: list of 2^d leaf values. Returns list of levels (level 0 = leaves)."""
    lev = [x]
    h = 0
    while len(lev[-1]) > 1:
        h += 1
        c = lev[-1]
        if is_and(h):
            lev.append([c[2 * i] * c[2 * i + 1] for i in range(len(c) // 2)])
        else:
            lev.append([1 - (1 - c[2 * i]) * (1 - c[2 * i + 1]) for i in range(len(c) // 2)])
    return lev

def gradient(x):
    lev = evaluate(x)
    d = len(lev) - 1
    g = [1.0]
    for h in range(d, 0, -1):
        c = lev[h - 1]
        ng = [0.0] * len(c)
        for i in range(len(g)):
            u, v = c[2 * i], c[2 * i + 1]
            if is_and(h):
                ng[2 * i], ng[2 * i + 1] = g[i] * v, g[i] * u
            else:
                ng[2 * i], ng[2 * i + 1] = g[i] * (1 - v), g[i] * (1 - u)
        g = ng
    return lev[d][0], g

def owen_phi(q, a, nodes):
    """phi_i = Int_0^1 [(q_i+a_i) dR(t(q+a)) - q_i dR(t q)] dt (dR/dx_i does not depend on x_i)."""
    J = len(q)
    phi = [0.0] * J
    xs, ws = nodes
    for t, w in zip(xs, ws):
        _, g1 = gradient([t * (q[i] + a[i]) for i in range(J)])
        _, g0 = gradient([t * q[i] for i in range(J)])
        for i in range(J):
            phi[i] += w * ((q[i] + a[i]) * g1[i] - q[i] * g0[i])
    return phi

def shapley_subsets(q, a):
    J = len(q)
    v = {}
    for m in range(1 << J):
        x1 = [(q[i] + a[i]) if m >> i & 1 else 0.0 for i in range(J)]
        x0 = [q[i] if m >> i & 1 else 0.0 for i in range(J)]
        v[m] = evaluate(x1)[-1][0] - evaluate(x0)[-1][0]
    phi = [0.0] * J
    f = math.factorial
    for i in range(J):
        for m in range(1 << J):
            if m >> i & 1:
                continue
            s = bin(m).count("1")
            phi[i] += f(s) * f(J - 1 - s) / f(J) * (v[m | 1 << i] - v[m])
    return phi

def uniform_weights(d, q, nodes):
    """Ibar, interaction weight and W for the uniform point (same for every leaf)."""
    xs, ws = nodes
    Ibar = inter = 0.0
    for t, w in zip(xs, ws):
        v = [t * q]
        for h in range(1, d + 1):
            v.append(v[-1] ** 2 if is_and(h) else 1 - (1 - v[-1]) ** 2)
        s = [None] + [(v[h - 1] if is_and(h) else 1 - v[h - 1]) for h in range(1, d + 1)]
        D = [1.0]
        for h in range(1, d + 1):
            D.append(D[-1] * s[h])
        U = [1.0] * (d + 1)
        for h in range(d - 1, -1, -1):
            U[h] = U[h + 1] * s[h + 1]
        Ibar += w * D[d]
        for h in range(1, d + 1):       # LCA at height h: 2^(h-1) partners, |d2| = U_h D_(h-1)^2
            inter += w * t * q * (2 ** (h - 1)) * U[h] * D[h - 1] ** 2
    return Ibar, inter

def first_order_matrix(d, q, nodes):
    """M[i][j] with phi = M a + O(a^2): M_ii = Ibar, M_ij = q Int t d2R_ij(tq) dt (signed)."""
    xs, ws = nodes
    J = 2 ** d
    Ibar = 0.0
    K = [0.0] * (d + 1)
    for t, w in zip(xs, ws):
        v = [t * q]
        for h in range(1, d + 1):
            v.append(v[-1] ** 2 if is_and(h) else 1 - (1 - v[-1]) ** 2)
        s = [None] + [(v[h - 1] if is_and(h) else 1 - v[h - 1]) for h in range(1, d + 1)]
        D = [1.0]
        for h in range(1, d + 1):
            D.append(D[-1] * s[h])
        U = [1.0] * (d + 1)
        for h in range(d - 1, -1, -1):
            U[h] = U[h + 1] * s[h + 1]
        Ibar += w * D[d]
        for h in range(1, d + 1):
            K[h] += w * t * q * U[h] * D[h - 1] ** 2 * (1 if is_and(h) else -1)
    def lca(i, j):
        h = 0
        while i != j:
            i >>= 1; j >>= 1; h += 1
        return h
    M = [[Ibar if i == j else K[lca(i, j)] for j in range(J)] for i in range(J)]
    return M, Ibar, K

def main():
    random.seed(198)
    nodes = gl_nodes(96)
    print("A. Owen formula against Shapley by subsets (random q, a)")
    worst = 0.0
    for d in (2, 3):
        for rep in range(5):
            J = 2 ** d
            q = [random.uniform(0.1, 0.9) for _ in range(J)]
            a = [random.uniform(0, 0.08) if random.random() < 0.6 else 0.0 for _ in range(J)]
            p1 = owen_phi(q, a, nodes); p2 = shapley_subsets(q, a)
            worst = max(worst, max(abs(x - y) for x, y in zip(p1, p2)))
    print("   max abs difference: %.2e" % worst)

    print("B. table of Section 238 (a = 0.01 on a random set of the stated size; 3 seeds for fractions < 1)")
    print("   d  frac  total      sum|phi|/total   sum a W/total   sum a sens/total   W")
    for d in range(2, 11):
        J = 2 ** d
        Ibar, inter = uniform_weights(d, QS, nodes)
        W = Ibar + inter
        _, g = gradient([QS] * J)
        sens = g[0]
        nd = nodes if d <= 8 else gl_nodes(64)
        for frac in (1.0, 0.5, 0.25):
            res = []
            for seed in range(1 if frac == 1.0 else 3):
                rnd = random.Random(1000 * d + seed)
                S = set(rnd.sample(range(J), int(round(frac * J))))
                a = [0.01 if i in S else 0.0 for i in range(J)]
                q = [QS] * J
                tot = evaluate([q[i] + a[i] for i in range(J)])[-1][0] - evaluate(q)[-1][0]
                phi = owen_phi(q, a, nd)
                assert abs(sum(phi) - tot) < 1e-9, (sum(phi), tot)
                res.append((tot, sum(abs(x) for x in phi) / tot, sum(a) * W / tot, sum(a) * sens / tot))
            print("   %2d %.2f  %s  %s  %s  %s  %.3f" % (d, frac,
                  "/".join("%.3e" % r[0] for r in res), "/".join("%.3f" % r[1] for r in res),
                  "/".join("%.2f" % r[2] for r in res), "/".join("%.3f" % r[3] for r in res), W))
            sys.stdout.flush()

    print("C. auditor lemma of run 98 on these trees: interaction weight (<= 2) and W (<= 3), q = q*, 0.9, 0.99, 0.3")
    for q in (QS, 0.9, 0.99, 0.3):
        out = []
        for d in range(2, 15):
            Ibar, inter = uniform_weights(d, q, nodes)
            out.append("%.3f" % inter)
        print("   q = %.3f: interaction weight d = 2..14: %s" % (q, " ".join(out)))

    print("D. adversarial signal sets, first order: max over 0/1 patterns of sum|M a| / (sens * |a|)")
    for d in (2, 3, 4):
        J = 2 ** d
        M, Ibar, K = first_order_matrix(d, QS, nodes)
        _, g = gradient([QS] * J); sens = g[0]
        best = (0, None)
        for m in range(1, 1 << J):
            idx = [j for j in range(J) if m >> j & 1]
            r = sum(abs(sum(M[i][j] for j in idx)) for i in range(J)) / (sens * len(idx))
            if r > best[0] + 1e-12:
                best = (r, m)
        print("   d = %d: exhaustive maximum %.4f at pattern %s (K by LCA height: %s)" % (
            d, best[0], format(best[1], "0%db" % J), " ".join("%+.4f" % k for k in K[1:])))
    for d in range(5, 11):
        J = 2 ** d
        M, Ibar, K = first_order_matrix(d, QS, nodes)
        _, g = gradient([QS] * J); sens = g[0]
        out = []
        for name, idx in (("one leaf", [0]), ("one block of 4", [0, 1, 2, 3]), ("half tree", list(range(J // 2))),
                          ("one leaf per AND", list(range(0, J, 2))), ("one leaf per block of 4", list(range(0, J, 4)))):
            r = sum(abs(sum(M[i][j] for j in idx)) for i in range(J)) / (sens * len(idx))
            out.append("%s %.3f" % (name, r))
        # greedy ascent from random starts
        rnd = random.Random(d)
        bestg = 0.0
        if d <= 7:
            for start in range(3):
                cur = set(rnd.sample(range(J), rnd.randint(1, J // 2)))
                col = [sum(M[i][j] for j in cur) for i in range(J)]
                val = sum(abs(c) for c in col) / (sens * len(cur))
                improved = True
                while improved:
                    improved = False
                    for j in rnd.sample(range(J), J):
                        sgn = -1 if j in cur else 1
                        if sgn == -1 and len(cur) == 1:
                            continue
                        ncol = [col[i] + sgn * M[i][j] for i in range(J)]
                        nv = sum(abs(c) for c in ncol) / (sens * (len(cur) + sgn))
                        if nv > val + 1e-12:
                            col, val, improved = ncol, nv, True
                            cur ^= {j}
                bestg = max(bestg, val)
            out.append("greedy %.3f" % bestg)
        print("   d = %d: %s" % (d, "; ".join(out)))

if __name__ == "__main__":
    main()
