#!/usr/bin/env python3
"""Audit run 242, pass 1 of proofs/MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md (ChatGPT round 13).
Standard library only.  python3 audits/scripts/audit_np_sharp_bound_boundary_dual_pass1.py
T1 Section 1: parameters (prime r, N, w, block budget, deficit constant C, exponent), padding reduction.
T2 Section 2: exact LPs B_s and Lambda_s on n = 3 (all f) and n = 4 (sample), B <= 1 + Lambda, the dual
   witness mu = nu - (delta_1 - delta_0), the min-max form, the path reduction for comparable pairs.
T3 Section 3: single-slice functions on n = 4, 5: boundary in two levels, B <= 2, witness mu feasible, value.
   Arithmetic of eta for s = n^(log n).
T4 Section 4: random maximal chain for HALF-CLIQUE_m, m = 4, 5, 6 exact: added edge uniform, threshold test
   has advantage Pr[T = t]; binomial inequality; range of m for K/n >= 1/5.
"""
import itertools, random, math
from fractions import Fraction as Fr
random.seed(242)

def wt(x): return bin(x).count("1")

def monotone_functions(n):
    N = 1 << n; out = []
    def rec(x, cur):
        if x == N:
            out.append(tuple(cur)); return
        lo = 0
        for j in range(n):
            if x >> j & 1 and cur[x ^ (1 << j)]: lo = 1
        for v in ((1,) if lo else (0, 1)):
            cur.append(v); rec(x + 1, cur); cur.pop()
    rec(0, [])
    return out

def simplex(A, b, c):
    """min c.x, A x = b, x >= 0 (exact, Bland).  Returns (value, x).  Rows may be redundant."""
    m = len(A); nv = len(A[0])
    T = []
    for i in range(m):
        s = 1 if b[i] >= 0 else -1
        T.append([Fr(A[i][j]) * s for j in range(nv)] + [Fr(1) if k == i else Fr(0) for k in range(m)] + [Fr(b[i]) * s])
    basis = [nv + i for i in range(m)]
    def run(cost, allowed):
        while True:
            ent = None
            for j in range(allowed):
                if j in basis: continue
                rc = cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(m) if T[i][j] != 0)
                if rc < 0: ent = j; break
            if ent is None: return
            best = None; row = None
            for i in range(m):
                if T[i][ent] > 0:
                    q = T[i][-1] / T[i][ent]
                    if best is None or q < best or (q == best and basis[i] < basis[row]):
                        best = q; row = i
            assert row is not None, "unbounded"
            pv = T[row][ent]; T[row] = [v / pv for v in T[row]]
            for i in range(m):
                if i != row and T[i][ent] != 0:
                    c0 = T[i][ent]; T[i] = [a - c0 * bb for a, bb in zip(T[i], T[row])]
            basis[row] = ent
    run([Fr(0)] * nv + [Fr(1)] * m, nv + m)
    assert sum(T[i][-1] for i in range(m) if basis[i] >= nv) == 0, "infeasible"
    for i in range(m):                      # drive artificials out where possible
        if basis[i] >= nv:
            for j in range(nv):
                if T[i][j] != 0 and j not in basis:
                    pv = T[i][j]; T[i] = [v / pv for v in T[i]]
                    for k in range(m):
                        if k != i and T[k][j] != 0:
                            c0 = T[k][j]; T[k] = [a - c0 * bb for a, bb in zip(T[k], T[i])]
                    basis[i] = j; break
    keep = [i for i in range(m) if basis[i] < nv]
    T[:] = [T[i] for i in keep]; basis[:] = [basis[i] for i in keep]; m = len(T)
    run([Fr(x) for x in c] + [Fr(0)] * (len(T[0]) - 1 - nv), nv)
    x = [Fr(0)] * nv
    for i in range(m): x[basis[i]] = T[i][-1]
    return sum(Fr(c[j]) * x[j] for j in range(nv)), x

def crit_edges(f, n):
    return [(x, x | (1 << j)) for x in range(1 << n) for j in range(n)
            if not x >> j & 1 and f[x] == 0 and f[x | (1 << j)] == 1]

def Lambda(funcs, f, n):
    N = 1 << n; G = len(funcs)
    A = [[g[x] for g in funcs] + [-g[x] for g in funcs] for x in range(N)]
    val, x = simplex(A, [f[x] for x in range(N)], [0] * G + [1] * G)
    return val, x[:G], x[G:]

def Bprimal(funcs, E):
    G = len(funcs)
    A = [[g[y] - g[x] for g in funcs] + [-1 if k == i else 0 for k in range(len(E))] for i, (x, y) in enumerate(E)]
    val, x = simplex(A, [1] * len(E), [1] * G + [0] * len(E))
    return val, x[:G]

def Bdual(funcs, E):
    # max sum v, sum_e v_e a_g(e) <= 1  ==  min -sum v, A v + slack = 1
    G = len(funcs)
    A = [[g[y] - g[x] for (x, y) in E] + [1 if k == i else 0 for k in range(G)] for i, g in enumerate(funcs)]
    val, x = simplex(A, [1] * G, [-1] * len(E) + [0] * G)
    return -val, x[:len(E)]

# ------------------------------------------------------------------ T1
def is_prime(r): return r > 1 and all(r % p for p in range(2, int(r ** 0.5) + 1))

def t1():
    worstC = 0; minratio = None
    for e in list(range(40, 400, 7)) + [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]:
        n_log = e                       # n = 2^e
        L = float(e); U = math.log2(L)
        for hname, h in (("1", 1), ("ceil log U", max(1, math.ceil(math.log2(U)))), ("floor U", int(U))):
            lo = math.ceil(L * L * U * U * h)
            r = next(p for p in range(lo, 2 * lo + 1) if is_prime(p))
            if 2 * r > 2 ** min(e, 1000) and e < 1000: continue        # N = 0: n too small
            # N = floor(n / 2r): log2 N >= e - 1 - log2 r - 1 when N >= 2
            logN_low = e - 1 - math.log2(r) - (1 if e < 60 else 1e-9)
            deficit = e - logN_low - (2 * math.log2(L) + 2 * math.log2(U) + math.log2(h))
            worstC = max(worstC, deficit)
            ratio = (math.sqrt(r) / math.log2(r)) / (L * math.sqrt(h))
            minratio = ratio if minratio is None else min(minratio, ratio)
            if e <= 400:
                n = 1 << e; N = n // (2 * r); w = math.isqrt(n // 4)
                assert N * r <= n // 2 and w * (w - 1) // 2 <= n // 8
                assert N * r + w * (w - 1) // 2 <= n
                if N >= 1:
                    assert math.floor(math.log2(N)) >= math.floor(e - 2 * math.log2(L) - 2 * math.log2(U) - math.log2(h) - 4)
    print("T1 parameters: block budget holds; deficit log n - log N - 2 log L - 2 log U - log h <= %.3f (so C = 4 works with the floor);" % worstC)
    print("   sqrt(r)/log r >= %.3f * L sqrt(h) on the grid (limit 1/2 as log r ~ 2U)" % minratio)
    assert worstC <= 3.01 and minratio > 0.15
    # deficit choice: h = max(1, min(floor U, floor 2^(d/2))) gives log h + C <= d once d >= 2C
    for d in [8, 9, 12.5, 20, 31.7]:
        for U in [3, 5.5, 40.0, 1e6]:
            h = max(1, min(math.floor(U), math.floor(2 ** (d / 2))))
            assert math.log2(h) + 4 <= d and h <= max(1, U)
    # padding reduction: G has a k-clique iff the padded graph on w vertices has a floor(w/2)-clique
    def has_clique(adj, nv, k):
        return any(all(adj[a][b] for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(range(nv), k))
    cnt = 0
    for trial in range(400):
        v = random.randint(2, 5); k = random.randint(2, v); w = random.choice([2 * v, 2 * v + 1, 2 * v + 3])
        p = random.random()
        adj = [[0] * w for _ in range(w)]
        for a, b in itertools.combinations(range(v), 2):
            adj[a][b] = adj[b][a] = int(random.random() < p)
        uni = range(v, v + w // 2 - k)
        assert v + w // 2 - k <= w
        for u in uni:
            for z in range(v + w // 2 - k):
                if z != u: adj[u][z] = adj[z][u] = 1
        assert has_clique(adj, v, k) == has_clique(adj, w, w // 2); cnt += 1
    print("T1 padding reduction CLIQUE(G, k) <-> HALF-CLIQUE_w: %d random instances agree" % cnt)

# ------------------------------------------------------------------ T2
def t2():
    stats = []
    for n, sample in ((3, None), (4, 14)):
        N = 1 << n
        mono = monotone_functions(n)
        nonzero = [g for g in mono if any(g)]
        proj = [tuple(x >> j & 1 for x in range(N)) for j in range(n)]
        thr = [tuple(int(wt(x) >= k) for x in range(N)) for k in range(0, n + 1)]
        small = list(dict.fromkeys(proj + thr + [tuple(int(x & m == m) for x in range(N)) for m in range(N)]))
        fs = [f for f in mono if any(f) and not all(f)]
        if sample: fs = random.sample(fs, sample)
        for classname, funcs in (("all monotone", nonzero), ("projections+thresholds+conjunctions", small)):
            mx = 0; tight = 0
            for f in fs:
                E = crit_edges(f, n)
                lam, a, b = Lambda(funcs, f, n)
                Bp, wv = Bprimal(funcs, E)
                Bd, v = Bdual(funcs, E)
                assert Bp == Bd                                    # LP duality
                assert Bp <= 1 + lam                               # the inequality of Section 2
                # primal proof: the positive coefficients cover the boundary and have mass 1 + lam
                assert all(sum(a[i] * (g[y] - g[x]) for i, g in enumerate(funcs)) >= 1 for (x, y) in E)
                assert sum(a) - sum(b) == 1 and sum(b) == lam
                # dual proof: mu = nu - (delta_1 - delta_0) is feasible for the full dual, value B - 1
                mu = [Fr(0)] * N
                for ve, (x, y) in zip(v, E): mu[y] += ve; mu[x] -= ve
                assert sum(mu[x] * f[x] for x in range(N)) == Bd
                mu[N - 1] -= 1; mu[0] += 1
                assert all(-1 <= sum(mu[x] * g[x] for x in range(N)) <= 0 for g in funcs)
                assert sum(mu[x] * f[x] for x in range(N)) == Bd - 1
                # min-max form: D = v / B has max coverage exactly 1/B; N, P marginals: d(N,P) = 0
                D = [ve / Bd for ve in v]
                cov = max(sum(De * (g[y] - g[x]) for De, (x, y) in zip(D, E)) for g in funcs)
                assert cov == 1 / Bd
                assert max(-sum(De * (g[y] - g[x]) for De, (x, y) in zip(D, E)) for g in funcs) == 0
                mx = max(mx, lam + 1 - Bp); tight += (Bp == 1 + lam)
            stats.append((n, classname, len(fs), tight, mx))
        # path reduction: comparable pairs (x <= y, f(x) = 0, f(y) = 1) pushed to the critical edge of a path
        for f in fs[:10]:
            pairs = [(x, y) for x in range(N) for y in range(N) if x & y == x and f[x] == 0 and f[y] == 1]
            for _ in range(20):
                sel = [random.choice(pairs) for _ in range(4)]
                pr = [Fr(random.randint(1, 5)) for _ in sel]; tot = sum(pr); pr = [p / tot for p in pr]
                edges = []
                for (x, y) in sel:
                    bits = [j for j in range(n) if (y ^ x) >> j & 1]; random.shuffle(bits)
                    cur = x; crit = []
                    for j in bits:
                        nxt = cur | (1 << j)
                        if f[cur] == 0 and f[nxt] == 1: crit.append((cur, nxt))
                        cur = nxt
                    assert len(crit) == 1
                    edges.append(crit[0])
                for g in nonzero:
                    assert sum(p * (g[e[1]] - g[e[0]]) for p, e in zip(pr, edges)) <= sum(p * (g[y] - g[x]) for p, (x, y) in zip(pr, sel))
    for s in stats:
        print("T2 n = %d, tests = %s: %d functions f, B = 1 + Lambda for %d of them, max gap 1 + Lambda - B = %s" % s)
    print("T2 path reduction: unique critical edge on every monotone path, coverage does not increase")

# ------------------------------------------------------------------ T3
def t3():
    for n, sample in ((4, None), (5, 40)):
        N = 1 << n; w = n // 2
        mono = [g for g in monotone_functions(n) if any(g)]
        slice_ = [x for x in range(N) if wt(x) == w]; M = len(slice_)
        Tw = tuple(int(wt(x) >= w) for x in range(N)); Tw1 = tuple(int(wt(x) >= w + 1) for x in range(N))
        if sample: sigs = [tuple(random.choice((-1, 1)) for _ in slice_) for _ in range(sample)]
        else: sigs = list(itertools.product((-1, 1), repeat=M))
        best = None; nchecked = 0; lpchecked = 0
        for sg in sigs:
            f = [0] * N
            for x in range(N):
                if wt(x) > w: f[x] = 1
            for x, s in zip(slice_, sg): f[x] = (1 + s) // 2
            assert all(f[x] <= f[x | (1 << j)] for x in range(N) for j in range(n))
            E = crit_edges(f, n)
            for (x, y) in E:
                assert wt(y) in (w, w + 1)
                assert (Tw[y] - Tw[x]) + (Tw1[y] - Tw1[x]) == 1          # the two thresholds cover: B <= 2
            if not any(f) or all(f): continue
            ints = [Fr(sum(s * g[x] for x, s in zip(slice_, sg)), M) for g in mono]
            eta = max(abs(v) for v in ints)                               # includes the constant 1
            if eta == 0: continue
            nu1 = Fr(sum(sg), M)
            mu = [Fr(0)] * N
            for x, s in zip(slice_, sg): mu[x] += Fr(s, M)
            mu[0] -= nu1                                                  # nu0
            mu[N - 1] -= eta; mu[0] += eta
            mu = [v / (2 * eta) for v in mu]
            for g in mono:
                val = sum(mu[x] * g[x] for x in range(N))
                assert -1 <= val <= 0
            obj = sum(mu[x] * f[x] for x in range(N))
            assert obj == ((1 + nu1) / 2 - eta) / (2 * eta) and obj >= ((1 - eta) / 2 - eta) / (2 * eta)
            nchecked += 1
            if n == 4 and nchecked % 7 == 0:
                lam, _, _ = Lambda(mono, f, n); assert lam >= obj; lpchecked += 1
                if best is None or lam > best[0]: best = (lam, obj, eta)
        print("T3 n = %d: %d slice functions: boundary inside levels w, w+1 (B <= 2), witness mu feasible, value formula exact; LP Lambda >= witness in %d cases (largest Lambda seen %s, witness %s, eta %s)"
              % (n, nchecked, lpchecked, *(best if best else ("-", "-", "-"))))
    # arithmetic of eta at s = n^(log n), Q = (n + s + 2)^(C (s + 1)), C = 4
    for n in [2 ** 10, 2 ** 12, 2 ** 14, 2 ** 16, 2 ** 20]:
        lg = math.log2(n); log2s = lg * lg
        # ln(2Q + 2) <= ln 4 + C (s + 1) ln(n + s + 2) <= 2 + 4 * 2 s * (log2 s + 1) * ln 2
        log2_lnQ = math.log2(2 + 8 * (log2s + 1) * math.log(2)) + log2s
        log2M_low = n - math.log2(n + 1)
        log2eta = 0.5 * (2 + log2_lnQ - log2M_low)
        print("   n = %d: log2 eta <= %.1f = -n/2 + %.1f; log2(1/eta)/(n/2) = %.4f" % (n, log2eta, log2eta + n / 2, -log2eta / (n / 2)))
    # union bound: 2 (Q+1) exp(-M eta^2 / 2) with eta^2 = 4 ln(2Q+2)/M equals 2(Q+1)/(2Q+2)^2 < 1
    for Q in [1, 10, 10 ** 6]: assert 2 * (Q + 1) / (2 * Q + 2) ** 2 < 1

# ------------------------------------------------------------------ T4
def t4():
    for m in (4, 5, 6):
        k = m // 2
        edges = list(itertools.combinations(range(m), 2)); n = len(edges)
        idx = {e: i for i, e in enumerate(edges)}
        cl = [sum(1 << idx[e] for e in itertools.combinations(S, 2)) for S in itertools.combinations(range(m), k)]
        F = [0] * (1 << n)
        for S in range(1 << n): F[S] = int(any(S & c == c for c in cl))
        fact = math.factorial
        pe = [Fr(0)] * n; pT = [Fr(0)] * (n + 1)
        for S in range(1 << n):
            if F[S]: continue
            t = wt(S) + 1
            wgt = Fr(fact(t - 1) * fact(n - t), fact(n))
            for i in range(n):
                if not S >> i & 1 and F[S | (1 << i)]:
                    pe[i] += wgt; pT[t] += wgt
        assert sum(pT) == 1 and all(p == Fr(1, n) for p in pe)
        # advantage of g_t = [|x| >= t] on (P, N) is Pr[T = t]; best threshold
        t_best = max(range(n + 1), key=lambda t: pT[t])
        print("T4 m = %d (n = %d, k = %d): added edge uniform (each coordinate discrepancy exactly 1/n = %s); max_t Pr[T = t] = %s at t = %d, ratio to 1/n: %.2f"
              % (m, n, k, Fr(1, n), pT[t_best], t_best, float(pT[t_best] * n)))
    # binomial inequality and the constants
    first_ok = None
    for m in range(4, 400):
        n = m * (m - 1) // 2; k = m // 2; K = k * (k - 1) // 2; a = 16 * m
        ok15 = Fr(K, n) >= Fr(1, 5)
        if a < n:
            lhs = Fr(math.comb(n - K, a), math.comb(n, a))
            assert lhs <= Fr(n - K, n) ** a
            assert float(Fr(n - K, n)) ** a <= math.exp(-a * K / n) * (1 + 1e-12)
            if ok15:
                assert math.exp(-a * K / n) * 2 ** m <= math.exp(-2.5 * m)
        if m >= 15: assert ok15
        if a < n and ok15 and first_ok is None: first_ok = m
    bad = [m for m in range(4, 60) if Fr((m // 2) * (m // 2 - 1), m * (m - 1)) < Fr(1, 5)]
    print("T4 K/n < 1/5 exactly for m in %s; a = 16 m < n and K/n >= 1/5 from m = %d; then Pr[F(G_j0) = 1] <= exp(-2.5 m)" % (bad, first_ok))

if __name__ == "__main__":
    t1(); t2(); t3(); t4()
    print("ALL TESTS PASSED")
