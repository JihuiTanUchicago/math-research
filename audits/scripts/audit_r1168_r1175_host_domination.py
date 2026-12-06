#!/usr/bin/env python3
"""Audit run 69: MILESTONE_B_FILTERS_CLAUDE.md Sections 27 to 34 (rounds 1168 to 1175).
Modes: kc (Lemma KC / ALPHA scan), np (Lemma NP), comp (Russo-Margulis normalisation of Lemma COMP),
pc (Conjecture PC counterexamples: C5 at k=3, wheel W5 at k=4), cd (Lemma CD max-codegree attack),
cc (Theorem CC: sprinkling domination, union over clique sizes only).
Python 3 standard library only.  Usage: python3 audit_r1168_r1175_host_domination.py MODE"""
import sys, random, math, itertools
from math import comb

def popc(x): return bin(x).count("1")

def witness(m, k, alpha, p, rng, balanced=False):
    """returns (label list, adjacency bitmasks, giant vertex list). label 0 = giant part."""
    if balanced:
        parts = k - 1
        lab = [i % parts for i in range(m)]
    else:
        q = k - 2
        g = int(round(alpha * m))
        lab = [0] * g + [1 + (i % q) for i in range(m - g)]
    rng.shuffle(lab)
    adj = [0] * m
    for u in range(m):
        for v in range(u + 1, m):
            if lab[u] != lab[v] and rng.random() < p:
                adj[u] |= 1 << v; adj[v] |= 1 << u
    return lab, adj

def cliques_in(adj, cand, r):
    """number of K_r inside the vertex set cand (bitmask)"""
    if r == 0: return 1
    if r == 1: return popc(cand)
    tot = 0
    c = cand
    while c:
        v = c & -c; i = v.bit_length() - 1; c ^= v
        tot += cliques_in(adj, c & adj[i], r - 1)   # c already has only higher... (bits above removed ones)
    return tot

def C_r(q, r, alpha):
    """host-domination ratio of Lemma KC; returns (C_r, G, gs, ss) with the three expectations divided by
    C(q, r) x^r (ratios of binomials written out to avoid underflow)."""
    x = (1 - alpha) / q
    G = 1.0
    gs = (q - r) / q
    ss = (q - r) * (q - r - 1) / (q * (q - 1)) + alpha * r * (q - r) / (q * (q - 1)) / x
    wgs = alpha * (1 - alpha); wss = (1 - alpha) ** 2 * (1 - 1 / q) / 2
    return G * (wgs + wss) / (wgs * gs + wss * ss), G, gs, ss

def mode_kc():
    worst = 0; arg = None; notlast = 0; alpha_viol = 0
    for q in list(range(2, 201)) + [300, 500, 1000]:
        for a in [0.5, 0.501, 0.55, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]:
            best = (0, None)
            for r in range(1, q):
                c, G, gs, ss = C_r(q, r, a)
                if c > best[0]: best = (c, r)
                if ss < G * (1 - 1e-12): alpha_viol += 1
            if best[1] != q - 1: notlast += 1
            if best[0] > worst: worst, arg = best[0], (q, best[1], a)
    print("max C_r over q in 2..200, 300, 500, 1000, 10 values of alpha in [0.5, 0.999], 1 <= r <= q-1: %.6f at (q, r, alpha) = %s" % (worst, arg))
    print("number of (q, alpha) where the max over r is NOT at r = q-1:", notlast)
    print("violations of 'small-small expectation >= e expectation' (Lemma ALPHA, alpha >= 1/2):", alpha_viol)
    for q in [4, 10, 30]:
        print("q = %d:" % q, ["%.2f" % max(C_r(q, r, a)[0] for r in range(1, q)) for a in [0.5, 0.6, 0.8, 0.95]])
    print("limit (1 + alpha)/alpha at r = q-1, q -> infinity: alpha = 0.5 gives 3; C_{q-1} at q = 10^6, alpha = 0.5: %.6f" %
          ((1 - .5) * (.25 + .125 * (1 - 1e-6)) / (.25 * .5 / 1e6 + .125 * (1 - 1e-6) * .5)))
    # alpha < 1/2: e extreme
    print("alpha = 0.4, q = 5, r = q-1: e / small-small = %.3f (formula (1-alpha)/alpha = 1.5)" % (C_r(5, 4, .4)[1] / C_r(5, 4, .4)[3]))

def mode_np():
    rng = random.Random(1)
    for q in [4, 10, 1000]:
        a = .5
        form = 3 * a * (1 - a) ** 2 * (1 - 1 / q) + (1 - a) ** 3 * (1 - 1 / q) * (1 - 2 / q)
        c0 = 1 - a * a - (1 - a) ** 2 / q
        N = 400000; hit = 0
        for _ in range(N):
            l = [0 if rng.random() < a else 1 + rng.randrange(q) for _ in range(3)]
            hit += (l[0] != l[1] and l[1] != l[2] and l[0] != l[2])
        print("q = %4d: formula %.4f, Monte Carlo (independent labels) %.4f, c0^3 = %.4f" % (q, form, hit / N, c0 ** 3))

def mode_comp():
    # exact check on a small monotone function: g = majority-like threshold of a random monotone DNF on 8 bits
    rng = random.Random(2)
    nb = 8
    terms = [rng.sample(range(nb), 3) for _ in range(5)]
    def g(x): return int(any(all(x >> i & 1 for i in t) for t in terms))
    def E(p, cond=None):
        tot = 0
        for x in range(1 << nb):
            w = 1
            for i in range(nb): w *= p if x >> i & 1 else 1 - p
            tot += w * g(x)
        return tot
    p = 0.6; h = 1e-6
    deriv = (E(p + h) - E(p - h)) / (2 * h)
    piv = 0; inf_uncond = 0
    for j in range(nb):
        for x in range(1 << nb):
            w = 1
            for i in range(nb): w *= p if x >> i & 1 else 1 - p
            d = g(x | 1 << j) - g(x & ~(1 << j))
            piv += w * d
            inf_uncond += w * (g(x | 1 << j) - g(x))
    print("d/dp E g = %.6f; sum_j Pr[j pivotal] = %.6f; sum_j E[g(X+j) - g(X)] = %.6f = (1-p) x pivotal sum = %.6f" %
          (deriv, piv, inf_uncond, (1 - p) * piv))
    print("the note's '(1 - p) sum Inf_j' with Inf_j = E[g(X+j)-g(X) | X_j = 0] = Pr[pivotal] would be %.6f (not the derivative)" % ((1 - p) * piv))

def copies_through(adj, m, u, v, pattern):
    """number of labelled embeddings of the pattern (list of edges on vertices 0..t-1, edge (0,1) first) into
    the graph adj + uv mapping (0,1) -> (u,v); brute force."""
    t = 1 + max(max(e) for e in pattern)
    A = [a for a in adj]
    A[u] |= 1 << v; A[v] |= 1 << u
    cnt = 0
    others = [w for w in range(m) if w != u and w != v]
    for tup in itertools.permutations(others, t - 2):
        img = (u, v) + tup
        if all(A[img[a]] >> img[b] & 1 for a, b in pattern): cnt += 1
    return cnt

def mode_pc():
    rng = random.Random(3)
    C5 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]
    W5 = C5 + [(5, i) for i in range(5)]
    for name, pat, k, m in [("C5, k = 3 (clique number 2 = k-1, chromatic number 3 = k)", C5, 3, 16),
                            ("wheel W5 = C5 join K1, k = 4 (clique number 3 = k-1, chromatic number 4 = k)", W5, 4, 14)]:
        sg = sh = 0; ng = nh = 0
        for _ in range(6):
            lab, adj = witness(m, k, .5, .7, rng)
            giant = [v for v in range(m) if lab[v] == 0]
            for _ in range(4):
                u, v = rng.sample(giant, 2); sg += copies_through(adj, m, u, v, pat); ng += 1
            host_absent = [(a, b) for a in range(m) for b in range(a + 1, m) if lab[a] != lab[b] and not adj[a] >> b & 1]
            for a, b in rng.sample(host_absent, min(4, len(host_absent))):
                sh += copies_through(adj, m, a, b, pat); nh += 1
        print("%s: mean embeddings created by a giant pair = %.1f, by an absent host pair = %.1f  (C_P = %s)" %
              (name, sg / ng, sh / nh, "infinite" if sh == 0 else "%.2f" % (sg / ng / (sh / nh))))

def mode_cd():
    rng = random.Random(4)
    for bal, m, k in [(True, 400, 5), (False, 400, 5)]:
        res = []
        for t in range(60):
            lab, adj = witness(m, k, .5, .6, rng, balanced=bal)
            mx = 0
            for u in range(m):
                a = adj[u] >> (u + 1); v = u + 1
                while a:
                    if a & 1:
                        c = popc(adj[u] & adj[v])
                        if c > mx: mx = c
                    a >>= 1; v += 1
            if bal:
                cands = [(u, v) for u in range(m) for v in range(u + 1, min(m, u + 60)) if lab[u] == lab[v]]
            else:
                cands = [(u, v) for u in range(m) for v in range(u + 1, min(m, u + 60)) if lab[u] == 0 and lab[v] == 0]
            u, v = rng.choice(cands)
            res.append((mx, popc(adj[u] & adj[v])))
        # best fixed theta, fitted on first half, evaluated on second half
        half = len(res) // 2
        best = max(range(0, m), key=lambda th: sum(1 for mx, ce in res[:half] if max(mx, ce) >= th > mx))
        adv = sum(1 for mx, ce in res[half:] if max(mx, ce) >= best > mx) / (len(res) - half)
        print("%s m = %d k = %d p = 0.6: mean max host codegree %.1f, mean codegree of e %.1f, Pr[e exceeds the host max] = %.3f, held-out advantage of the fitted threshold = %.3f" %
              ("balanced" if bal else "giant   ", m, k, sum(r[0] for r in res) / len(res), sum(r[1] for r in res) / len(res),
               sum(1 for r in res if r[1] > r[0]) / len(res), adv))

def mode_cc():
    rng = random.Random(5)
    for (m, k, alpha, p) in [(64, 6, .5, .7), (96, 6, .5, .7)]:
        q = k - 2; R = q - 1; rs = list(range(1, R + 1))
        Cstar = max(C_r(q, r, alpha)[0] for r in rs)
        stats = {K: 0 for K in (1, 2, 4, 8)}; statsper = {K: 0 for K in (1, 2, 4, 8)}
        ratio = {r: [] for r in rs}; maxterm = {r: [] for r in rs}; tot = 0
        for trial in range(12):
            lab, adj = witness(m, k, alpha, p, rng)
            giant = [v for v in range(m) if lab[v] == 0]
            H = [(a, b) for a in range(m) for b in range(a + 1, m) if lab[a] != lab[b]]
            absent = [(a, b) for a, b in H if not adj[a] >> b & 1]
            D = {r: [cliques_in(adj, adj[a] & adj[b], r) for a, b in absent] for r in rs}
            u, v = rng.sample(giant, 2)
            De = {r: cliques_in(adj, adj[u] & adj[v], r) for r in rs}
            for r in rs:
                avg = sum(D[r]) / len(D[r])
                ratio[r].append(De[r] / avg); maxterm[r].append(max(D[r]) / avg)
            for K in stats:
                qq = K * (Cstar + math.log(2 * R)) / ((1 - p) * len(H))
                for rep in range(100):
                    gain = {r: 0 for r in rs}
                    for idx in range(len(absent)):
                        if rng.random() < qq:
                            for r in rs: gain[r] += D[r][idx]
                    ok = all(gain[r] >= De[r] for r in rs)
                    stats[K] += ok
                    statsper[K] = qq * len(H)
            tot += 100
        print("m = %d, k = %d, alpha = %.1f, p = %.1f, clique sizes r + 2 = 3..%d (R = %d sizes), C* = %.2f" % (m, k, alpha, p, R + 2, R, Cstar))
        for r in rs:
            print("   r = %d: Delta_e / avg_absent-host Delta = %.2f (Lemma KC: %.2f);  max_j Delta_j / avg = %.2f" %
                  (r, sum(ratio[r]) / len(ratio[r]), C_r(q, r, alpha)[0], max(maxterm[r])))
        for K in sorted(stats):
            print("   K = %d (q |H| = %.1f): Pr[sprinkled gain >= Delta_e for ALL sizes simultaneously] = %.3f" % (K, statsper[K], stats[K] / tot))

if __name__ == "__main__":
    {"kc": mode_kc, "np": mode_np, "comp": mode_comp, "pc": mode_pc, "cd": mode_cd, "cc": mode_cc}[sys.argv[1]]()
