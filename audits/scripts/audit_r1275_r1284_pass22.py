#!/usr/bin/env python3
"""Audit run 194, pass 22 on proofs/STATUS_ROUTE_B_CLAUDE.md (rounds 1275 to 1284).
Independent of audits/scripts/audit_r1279_r1284_slices_repairs.py (run 84); standard library + gcc only.
  rmi : Lemma RMI (R340) in exact rational arithmetic: all 20 monotone functions on 3 vertices, random monotone
        functions on 4 and 5 vertices, p' in {1/10, 1/2, 9/10}, every u.
  thr : edge-count threshold (F187, R339 (a), run 84 item 1): exact enumeration on 6 vertices with ALL minimal
        repairs (C program), and the pointwise ratio of (**) for large n with an exact cover probability.
  sls : Lemma SLS (R337) on negation chains (each NOT feeds the next), up to 5 negations.
  top : F188 (Section 143): Monte Carlo of the number of vertices of maximum degree in G(n, 1/2) on the event
        {maxdeg = d - 1}, d - 1 = sample median of the maximum degree (the step 'Pr[a top vertex lies in K] >= c a E[#top]').
Usage: python3 audit_r1275_r1284_pass22.py [rmi|thr|sls|top]   (no argument: all; about 25 s)"""
import sys, os, random, subprocess, tempfile
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, lgamma, log, exp

def pairs(n): return [(i, j) for i in range(n) for j in range(i + 1, n)]

def mode_rmi():
    rng = random.Random(194)
    worst = {}
    tests = viol = eqfail = 0
    for n, nf in ((3, None), (4, 300), (5, 60)):
        P = pairs(n); N = len(P); idx = {e: i for i, e in enumerate(P)}
        EU = {U: sum(1 << idx[e] for e in combinations(U, 2)) for u in range(2, n + 1) for U in combinations(range(n), u)}
        if nf is None:   # all monotone functions on 3 pairs
            fs = []
            for tt in range(1 << (1 << N)):
                if all(not (tt >> W & 1) or (tt >> (W | 1 << i) & 1) for W in range(1 << N) for i in range(N)): fs.append(tt)
            assert len(fs) == 20
        else:
            fs = []
            for _ in range(nf):
                mts = [sum(1 << i for i in rng.sample(range(N), rng.randint(1, N))) for _ in range(rng.randint(1, 6))]
                tt = 0
                for W in range(1 << N):
                    if any(W & m == m for m in mts): tt |= 1 << W
                fs.append(tt)
        for tt in fs:
            g = lambda W: tt >> W & 1
            # integer counts by |W|: pivotal (e, W with e absent), repairs of size u on g = 0
            piv = [0] * (N + 1); rep = {u: [0] * (N + 1) for u in range(2, n + 1)}
            for W in range(1 << N):
                w = bin(W).count('1')
                for i in range(N):
                    if not W >> i & 1 and g(W | 1 << i) != g(W): piv[w] += 1     # e absent, pivotal
                if not g(W):
                    for U, m in EU.items():
                        if g(W | m): rep[len(U)][w] += 1
            for p in (Fr(1, 10), Fr(1, 2), Fr(9, 10)):
                pr = [p ** w * (1 - p) ** (N - w) for w in range(N + 1)]
                # Inf_e = Pr[e pivotal] = Pr[e absent and pivotal] / (1 - p); I = sum_e Inf_e
                I = sum(piv[w] * pr[w] for w in range(N + 1)) / (1 - p)
                for u in range(2, n + 1):
                    lhs = sum(rep[u][w] * pr[w] for w in range(N + 1))
                    rhs = (1 - p) * (1 + 1 / p) ** (comb(u, 2) - 1) * comb(n - 2, u - 2) * I
                    tests += 1
                    if lhs > rhs: viol += 1
                    if u == 2 and lhs != rhs: eqfail += 1
                    if rhs: worst[(n, u)] = max(worst.get((n, u), 0), lhs / rhs)
    print(f"rmi: {tests} exact tests (rational arithmetic); violations {viol}; u = 2 equality failures {eqfail}")
    print("rmi: max lhs/rhs by (n, u): " + ", ".join(f"({n},{u}) {float(v):.4f}" for (n, u), v in sorted(worst.items())))

def lbin(N, p, k): return lgamma(N + 1) - lgamma(k + 1) - lgamma(N - k + 1) + k * log(p) + (N - k) * log(1 - p)

def mode_thr():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as d:
        exe = os.path.join(d, 'thr6')
        subprocess.check_call(['gcc', '-O2', '-o', exe, os.path.join(here, 'audit_r1275_r1284_pass22_thr6.c')])
        out = subprocess.check_output([exe, '8']).decode().split('\n')
    theta, n, N = 8, 6, 15
    cnt, cov = {}, {}
    for ln in out:
        t = ln.split()
        if not t: continue
        if t[0] == 'C': cov[tuple(map(int, t[1:4]))] = int(t[4])
        else: cnt[tuple(map(int, t[0:3]))] = int(t[3])
    # (1) on deficit 1 the union of minimal repairs is exactly the set covered by absent pairs inside K
    d1 = {k: v for k, v in cnt.items() if k[0] == theta - 1}
    print(f"thr (1): deficit 1: union of minimal repairs = vertices covered by absent pairs inside K: {d1 == cov}"
          f" ({sum(d1.values())} pairs (W, K) = C(15,7) * 64 = {comb(15, 7) * 64})")
    # (2) exact (**) at n = 6, p' = 1/2: full B' versus the deficit-1 part, and the right side
    p = Fr(1, 2); I = N * comb(N - 1, theta - 1) * p ** (theta - 1) * (1 - p) ** (N - theta)
    for v0 in (3, 4):
        for kap in (Fr(1), Fr(3)):
            a = kap / n
            def lhs(only_d1):
                return sum(c * p ** w * (1 - p) ** (N - w) * a ** k * (1 - a) ** (n - k) * 2 ** v0 * comb(k, v0)
                           for (w, k, u), c in cnt.items() if u >= v0 and (not only_d1 or w == theta - 1))
            full, part = lhs(False), lhs(True)
            for Delta in (Fr(1, 10),):
                rhs = (1 + Delta * I) / (2 * N)
                print(f"thr (2): n = 6, theta = 8, p' = 1/2, v0 = {v0}, kappa = {kap}: left side of (**) = {float(full):.5f}"
                      f" (deficit-1 part {float(part):.5f}); right side (tau = 1, Delta = 0.1, I = {float(I):.4f}) = {float(rhs):.5f};"
                      f" ratio {float(full / rhs):.2f}")
    # (3) large n, pointwise at the central density q = 1/2, v0 = 3, kappa = log n, tau = 1, Delta = 0.1.
    # Lower bound for the left side: 2^3 Pr[|W| = theta - 1] sum_k Pr[|K| = k] C(k, 3) c_k, where c_k is the probability that
    # the absent pairs inside K cover >= 3 vertices, i.e. that at least two pairs inside K are absent. Given |W| = theta - 1
    # the absent set is a uniform (N - theta + 1)-subset; c_k is computed from the hypergeometric law (exact up to floats).
    for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        N = n * (n - 1) // 2; q = 0.5; th = int(q * N) + 1; kap = log(n); a = kap / n; Delta = 0.1; v0 = 3
        lpW = lbin(N, q, th - 1); I = N * exp(lbin(N - 1, q, th - 1))
        A = N - th + 1                                   # number of absent pairs
        s = 0.0
        for k in range(3, 200):
            M = k * (k - 1) // 2
            def lh(j):                                   # log Pr[exactly j of the M pairs inside K are absent]
                return (lgamma(M + 1) - lgamma(j + 1) - lgamma(M - j + 1)
                        + lgamma(N - M + 1) - lgamma(A - j + 1) - lgamma(N - M - A + j + 1)
                        - (lgamma(N + 1) - lgamma(A + 1) - lgamma(N - A + 1)))
            ck = 1 - exp(lh(0)) - exp(lh(1))
            s += exp(lbin(n, a, k)) * comb(k, 3) * ck
        left = 2 ** v0 * exp(lpW) * s; right = (1 + Delta * I) / (2 * N)
        print(f"thr (3): n = {n:.0e}: left >= {left:.3e}, right = {right:.3e}, ratio >= {left / right:.3e};"
              f" 2 (2 kappa)^3 / (3! Delta) = {2 * (2 * kap) ** 3 / (6 * Delta):.3e}")

def mode_sls():
    rng = random.Random(1279194)
    circuits = inputs = viol = nonmono = 0; maxK = 0
    for _ in range(300):
        n = rng.randint(2, 5); t = rng.randint(1, 5)
        # gates: ('x', i), ('and'|'or', a, b), ('not', a); negation j + 1 is forced to depend on negation j (a chain)
        gates = [('x', i) for i in range(n)]; nots = []
        for j in range(t):
            for _ in range(rng.randint(1, 3)):
                a = rng.randrange(len(gates)); b = nots[-1] if nots and rng.random() < 0.7 else rng.randrange(len(gates))
                gates.append((rng.choice(('and', 'or')), a, b))
            gates.append(('not', len(gates) - 1)); nots.append(len(gates) - 1)
        for _ in range(rng.randint(1, 3)):
            gates.append((rng.choice(('and', 'or')), nots[-1] if rng.random() < 0.5 else rng.randrange(len(gates)), rng.randrange(len(gates))))
        def ev(x, b=None):
            """values of all gates; if b is given, NOT gate j outputs the constant b[j]; returns (values, inputs of the NOTs)"""
            v = []; ins = []
            for g in gates:
                if g[0] == 'x': v.append(x >> g[1] & 1)
                elif g[0] == 'and': v.append(v[g[1]] & v[g[2]])
                elif g[0] == 'or': v.append(v[g[1]] | v[g[2]])
                else:
                    ins.append(v[g[1]]); v.append(1 - v[g[1]] if b is None else b[len(ins) - 1])
            return v, ins
        vecs = sorted(([(r >> (t - 1 - j)) & 1 for j in range(t)] for r in range(1 << t)), reverse=True)  # decreasing lex
        T = 2 ** (t + 1) - 1; Ks = []
        for x in range(1 << n):
            v, _ = ev(x); f = v[-1]; astar = [v[i] for i in nots]; R = vecs.index(astar); K = 2 * R + f; Ks.append(K)
            def le_lex(b):                                # the monotone formula of Step 1
                _, gb = ev(x, b)
                E = all(gb[j] for j in range(t) if b[j] == 0)
                return E or any(b[i] == 1 and gb[i] and all(gb[j] for j in range(i) if b[j] == 0) for i in range(t))
            for j in range(1, T + 1):
                r = j // 2
                if j % 2 == 0: val = le_lex(vecs[r])
                else:
                    val = (r + 1 < len(vecs) and le_lex(vecs[r + 1])) or (le_lex(vecs[r]) and ev(x, vecs[r])[0][-1] == 1)
                if bool(val) != (K >= j): viol += 1
            inputs += 1
        for x in range(1 << n):
            for i in range(n):
                if not x >> i & 1 and Ks[x | 1 << i] < Ks[x]: nonmono += 1
        maxK = max(maxK, max(Ks)); circuits += 1
    print(f"sls: {circuits} chained-negation circuits (t <= 5), {inputs} inputs: formula violations {viol};"
          f" K decreasing on a cube edge: {nonmono}; largest K reached {maxK} (T <= 63)")

def mode_top():
    rng = random.Random(1283)
    for n, samples in ((100, 3000), (200, 1000)):
        res = []
        for _ in range(samples):
            deg = [0] * n
            for i in range(n - 1):
                r = rng.getrandbits(n - i - 1); deg[i] += bin(r).count('1'); j = i + 1
                while r:
                    if r & 1: deg[j] += 1
                    r >>= 1; j += 1
            m = max(deg); res.append((m, deg.count(m)))
        med = sorted(m for m, _ in res)[samples // 2]
        tops = [c for m, c in res if m == med]
        kap = log(n); a = kap / n
        e1 = sum(tops) / len(tops); e2 = sum(1 - (1 - a) ** c for c in tops) / len(tops)
        print(f"top: n = {n}, {samples} samples, median maxdeg {med}: Pr[maxdeg = median] = {len(tops) / samples:.3f};"
              f" #top given that event: mean {e1:.3f}, max {max(tops)}; Pr[a top vertex in K] / (a E#top) = {e2 / (a * e1):.4f}")

if __name__ == '__main__':
    which = sys.argv[1:] or ['rmi', 'thr', 'sls', 'top']
    for m in which: {'rmi': mode_rmi, 'thr': mode_thr, 'sls': mode_sls, 'top': mode_top}[m]()
