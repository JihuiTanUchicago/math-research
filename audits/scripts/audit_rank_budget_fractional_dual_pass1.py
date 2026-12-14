#!/usr/bin/env python3
"""Audit run 221. Tests for
  proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md      (T1 to T3)
  proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md    (T4 to T8)
Standard library only. Functions on n bits are tuples of 0/1 indexed by the
bitmask x. "Size" is not modelled: a finite class G of monotone functions
plays the role of "monotone circuits of size <= S" (every proof step audited
here only uses membership in the class).
Run: python3 audits/scripts/audit_rank_budget_fractional_dual_pass1.py
"""
import itertools, random
from fractions import Fraction as Fr

random.seed(221)


def monotone_functions(n):
    N = 1 << n
    out = []
    def rec(x, cur):
        if x == N:
            out.append(tuple(cur)); return
        lo = 0
        for j in range(n):
            if x >> j & 1 and cur[x ^ (1 << j)]:
                lo = 1
        for v in ((1,) if lo else (0, 1)):
            cur.append(v); rec(x + 1, cur); cur.pop()
    rec(0, [])
    return out


def is_monotone(g, n):
    return all(g[x] <= g[x | (1 << j)] for x in range(1 << n) for j in range(n))


def AND(a, b): return tuple(u & v for u, v in zip(a, b))
def OR(a, b): return tuple(u | v for u, v in zip(a, b))
def wt(x): return bin(x).count("1")


def rand_dist(support):
    k = random.randint(1, min(4, len(support)))
    pts = random.sample(support, k)
    w = [random.randint(1, 5) for _ in pts]
    t = sum(w)
    d = {}
    for p, ww in zip(pts, w):
        d[p] = d.get(p, 0) + Fr(ww, t)
    return d


def E(d, g): return sum(p * g[x] for x, p in d.items())
def dist(G, P, N): return max(E(P, g) - E(N, g) for g in G)


def random_nested(mono, n, K):
    """nested A_0 = 1 >= ... >= A_K = 0 from random monotone functions"""
    N = 1 << n
    A = [tuple([1] * N)]
    for _ in range(K - 1):
        A.append(AND(A[-1], random.choice(mono)))
    A.append(tuple([0] * N))
    return A


# ---------------------------------------------------------------- T1, T2
def t1_t2():
    n = 4; N = 1 << n
    mono = monotone_functions(n)
    assert len(mono) == 168
    one = tuple([1] * N); zero = tuple([0] * N)
    coords = [tuple(x >> j & 1 for x in range(N)) for j in range(n)]
    cnt = 0; chains = 0; tight = 0; cap = 0
    for trial in range(1500):
        K = random.choice([2, 3, 4, 5, 8])
        A = random_nested(mono, n, K)
        H = [random.choice(mono) for _ in range(K)]
        B = [OR(A[i + 1], AND(A[i], H[i])) for i in range(K)]
        f = [0] * N
        for i in range(K):
            for x in range(N):
                if A[i][x] and not A[i + 1][x]:
                    f[x] = H[i][x]
        f = tuple(f)
        # Section 1
        for i in range(K):
            assert all(A[i][x] >= B[i][x] >= A[i + 1][x] for x in range(N))
            assert all(B[i][x] - A[i + 1][x] ==
                       (f[x] if A[i][x] and not A[i + 1][x] else 0) for x in range(N))
        r = [sum(A[i][x] for i in range(1, K)) for x in range(N)]
        assert all(sum(B[i][x] for i in range(K)) == r[x] + f[x] for x in range(N))
        # converse: any nested A_0 >= B_0 >= A_1 >= ... with alternating sum f
        # gives H_i = B_i correct on R_i
        Bp = []
        for i in range(K):
            g = OR(A[i + 1], AND(A[i], random.choice(mono)))
            Bp.append(g)
        fp = tuple(sum(Bp[i][x] - A[i + 1][x] for i in range(K)) for x in range(N))
        assert set(fp) <= {0, 1}
        for i in range(K):
            assert all(Bp[i][x] == fp[x] for x in range(N) if A[i][x] and not A[i + 1][x])
        cnt += 1
        # Section 2: chains, class G = {A_i} + {B_i} + constants + coordinates
        ones = [x for x in range(N) if f[x]]; zeros = [x for x in range(N) if not f[x]]
        if not ones or not zeros:
            continue
        G = set(A) | set(B) | {one, zero} | set(coords)
        for _ in range(3):
            M = random.randint(1, 6)
            comparable = random.random() < 0.5
            P = [rand_dist(ones)]; Nn = []
            ok = True
            for i in range(M):
                Nn.append(rand_dist(zeros))
                if i < M - 1:
                    if comparable:
                        # coupled pairs x <= y, f(x) = 0, f(y) = 1
                        pairs = [(x, y) for x in zeros for y in ones if x & y == x]
                        if not pairs:
                            ok = False; break
                        k = random.randint(1, min(3, len(pairs)))
                        sel = random.sample(pairs, k)
                        dn = {}; dp = {}
                        for (x, y) in sel:
                            dn[x] = dn.get(x, 0) + Fr(1, k); dp[y] = dp.get(y, 0) + Fr(1, k)
                        Nn[-1] = dn; P.append(dp)
                    else:
                        P.append(rand_dist(ones))
            if not ok:
                continue
            eps = [dist(G, P[i], Nn[i]) for i in range(M)]
            eta = [dist(G, Nn[i], P[i + 1]) for i in range(M - 1)]
            assert all(e >= 0 for e in eps + eta)
            # (1)
            for i in range(M):
                assert E(Nn[i], r) - E(P[i], r) >= 1 - K * eps[i]
            rhs = K - 1 + K * sum(eps) + (K - 1) * sum(eta)
            assert M <= rhs, (M, rhs)
            if M == rhs:
                tight += 1
            chains += 1
            if comparable:
                assert all(e == 0 for e in eta)
                assert M - 1 <= n + n * sum(eps)     # Section 3 capacity bound
                cap += 1
    print("T1 nested decompositions (n = 4): %d, identities of Section 1 and converse hold" % cnt)
    print("T2 chains: %d, inequality (1) and (2) hold (%d with equality); capacity bound on %d comparable chains"
          % (chains, tight, cap))
    # repeated pair: K*eps + (K-1)*eta >= 1 must hold for every opposite pair
    viol = 0; tested = 0; mn = None
    for trial in range(400):
        K = random.choice([2, 3, 4])
        A = random_nested(mono, n, K)
        H = [random.choice(mono) for _ in range(K)]
        B = [OR(A[i + 1], AND(A[i], H[i])) for i in range(K)]
        f = [0] * N
        for i in range(K):
            for x in range(N):
                if A[i][x] and not A[i + 1][x]:
                    f[x] = H[i][x]
        ones = [x for x in range(N) if f[x]]; zeros = [x for x in range(N) if not f[x]]
        if not ones or not zeros:
            continue
        G = set(A) | set(B) | {one, zero}
        for _ in range(5):
            P = rand_dist(ones); Q = rand_dist(zeros)
            v = K * dist(G, P, Q) + (K - 1) * dist(G, Q, P)
            tested += 1
            if v < 1:
                viol += 1
            mn = v if mn is None else min(mn, v)
    print("T2b repeated pair: K d(P,N) + (K-1) d(N,P) >= 1 on %d pairs (violations %d, minimum %s)"
          % (tested, viol, mn))
    assert viol == 0


# ---------------------------------------------------------------- T3
def t3():
    n = 6
    for w in range(n + 1):
        for x in range(1 << n):
            if wt(x) != w:
                continue
            for j in range(n):
                thr = 1 if wt(x & ~(1 << j)) >= w else 0
                assert thr == 1 - (x >> j & 1)
    print("T3 on every slice of n = 6: NOT x_j = [sum_{i != j} x_i >= w]")


# ---------------------------------------------------------------- exact LP
def solve_lp(funcs, f, N):
    """min sum b_g  s.t. sum (a_g - b_g) g = f, a, b >= 0, exact, Bland's rule.
    funcs must span R^N. Returns (value, a, b, y) with y the dual solution."""
    m = N; G = len(funcs)
    cols = [[Fr(g[x]) for x in range(m)] for g in funcs] + \
           [[Fr(-g[x]) for x in range(m)] for g in funcs]
    cost = [Fr(0)] * G + [Fr(1)] * G
    nv = 2 * G
    # phase 1 with artificial variables
    sign = [1 if f[x] >= 0 else -1 for x in range(m)]
    T = [[cols[j][i] * sign[i] for j in range(nv)] +
         [Fr(1) if k == i else Fr(0) for k in range(m)] + [Fr(f[i]) * sign[i]] for i in range(m)]
    basis = [nv + i for i in range(m)]

    def run(c, allowed):
        while True:
            # reduced costs
            y = None
            ent = None
            for j in range(allowed):
                if j in basis:
                    continue
                rc = c[j] - sum(c[basis[i]] * T[i][j] for i in range(m))
                if rc < 0:
                    ent = j; break
            if ent is None:
                return
            best = None; row = None
            for i in range(m):
                if T[i][ent] > 0:
                    q = T[i][-1] / T[i][ent]
                    if best is None or q < best or (q == best and basis[i] < basis[row]):
                        best = q; row = i
            assert row is not None, "unbounded"
            pv = T[row][ent]
            T[row] = [v / pv for v in T[row]]
            for i in range(m):
                if i != row and T[i][ent] != 0:
                    c0 = T[i][ent]
                    T[i] = [a - c0 * b for a, b in zip(T[i], T[row])]
            basis[row] = ent

    c1 = [Fr(0)] * nv + [Fr(1)] * m
    run(c1, nv + m)
    assert sum(T[i][-1] for i in range(m) if basis[i] >= nv) == 0, "infeasible"
    # drive artificials out
    for i in range(m):
        if basis[i] >= nv:
            for j in range(nv):
                if T[i][j] != 0 and j not in basis:
                    pv = T[i][j]
                    T[i] = [v / pv for v in T[i]]
                    for k in range(m):
                        if k != i and T[k][j] != 0:
                            c0 = T[k][j]
                            T[k] = [a - c0 * b for a, b in zip(T[k], T[i])]
                    basis[i] = j
                    break
            else:
                raise AssertionError("rank deficient")
    c2 = cost + [Fr(0)] * m
    run(c2, nv)
    xs = [Fr(0)] * nv
    for i in range(m):
        xs[basis[i]] = T[i][-1]
    val = sum(cost[j] * xs[j] for j in range(nv))
    # dual: solve B^T y = c_B
    Mx = [[cols[basis[i]][k] for k in range(m)] + [cost[basis[i]]] for i in range(m)]
    for col in range(m):
        p = next(i for i in range(col, m) if Mx[i][col] != 0)
        Mx[col], Mx[p] = Mx[p], Mx[col]
        pv = Mx[col][col]
        Mx[col] = [v / pv for v in Mx[col]]
        for i in range(m):
            if i != col and Mx[i][col] != 0:
                c0 = Mx[i][col]
                Mx[i] = [a - c0 * b for a, b in zip(Mx[i], Mx[col])]
    y = [Mx[i][-1] for i in range(m)]
    return val, xs[:G], xs[G:], y


def decreases(f, n):
    """max number of 1 -> 0 changes of f along a chain"""
    N = 1 << n
    best = {}
    for x in sorted(range(N), key=wt):
        b = 0
        for z in range(N):
            if z != x and z & x == z:           # z < x
                b = max(b, best[z] + (1 if f[z] == 1 and f[x] == 0 else 0))
        best[x] = b
    return max(best.values())


def check_dual(funcs, f, y, val, N):
    for g in funcs:
        s = sum(y[x] * g[x] for x in range(N))
        assert -1 <= s <= 0, s
    assert sum(y[x] * f[x] for x in range(N)) == val


def partition_check(funcs, f, a, b, N, noise):
    """Section 1 (ii) with U, V perturbed by at most eps/2 each."""
    U = [sum(a[i] * funcs[i][x] for i in range(len(funcs))) for x in range(N)]
    V = [sum(b[i] * funcs[i][x] for i in range(len(funcs))) for x in range(N)]
    am = sum(b)
    K = int(am) + 1 if am == int(am) else int(am) + 2      # least integer with am <= K - 1
    K = max(K, 1)
    eps = Fr(1, 100 * K); h = 1 - 4 * eps
    if noise:
        Uh = [u + eps / 2 * Fr(random.randint(-10, 10), 10) for u in U]
        Vh = [min(am, max(Fr(0), v + eps / 2 * Fr(random.randint(-10, 10), 10))) for v in V]
    else:
        Uh, Vh = U, V
    ell = int(am / h)
    assert ell <= K - 1
    for x in range(N):
        i = int(Vh[x] / h)
        assert 0 <= i <= ell
        Hi = 1 if Uh[x] >= i * h + 1 - 2 * eps else 0
        assert Hi == f[x]
    return ell


def t4_t5():
    n = 3; N = 8
    mono = [g for g in monotone_functions(n) if any(g)]
    assert len(mono) == 19
    hist = {}
    for bits in itertools.product((0, 1), repeat=N):
        val, a, b, y = solve_lp(mono, bits, N)
        d = decreases(bits, n)
        assert val == d, (bits, val, d)
        check_dual(mono, bits, y, val, N)
        assert sum(a) == sum(b) + bits[N - 1]
        ell = partition_check(mono, bits, a, b, N, False)
        assert ell == d
        for _ in range(5):
            partition_check(mono, bits, a, b, N, True)
        hist[d] = hist.get(d, 0) + 1
    print("T4 n = 3, class = all 19 nonzero monotone functions: Lambda(f) = max number of decreases on a chain "
          "for all 256 f; histogram", sorted(hist.items()), "; dual solution feasible with equal value")
    print("T5 threshold partition of Section 1 (ii) reproduces f for all 256 f (exact U, V and 5 perturbations "
          "of size <= eps/2 each); number of regions = Lambda + 1")


# ---------------------------------------------------------------- T6, T7
def strip(f, n, a, b):
    return tuple(0 if wt(x) < a else (1 if wt(x) > b else f[x]) for x in range(1 << n))


def t6_t7():
    n = 4; N = 16
    mono = [g for g in monotone_functions(n) if any(g)]
    monomials = [tuple(1 if x & S == S else 0 for x in range(N)) for S in range(N)]
    nontriv = [g for g in mono if g[0] == 0]
    stats = {"lp": 0, "cor": 0, "cor_tight": 0, "chain": 0, "strip": 0, "posLambda": 0, "sym": 0}
    best_ratio = Fr(0)
    for trial in range(60):
        f = random.choice(nontriv)
        cls = list(dict.fromkeys(monomials + random.sample(mono, 4)))
        D = random.choice([1, 2])
        with_strips = trial % 2 == 0
        gs = [strip(f, n, w, w + D - 1) for w in range(1 - D, n + 1)]
        # strip identity (Section 4)
        for x in range(N):
            assert sum(g[x] for g in gs) == wt(x) + D * f[x]
        assert all(is_monotone(g, n) for g in gs)
        if with_strips:
            cls = list(dict.fromkeys(cls + [g for g in gs if any(g)]))
        val, a, b, y = solve_lp(cls, f, N)
        check_dual(cls, f, y, val, N)
        stats["lp"] += 1
        if val > 0:
            stats["posLambda"] += 1
        if with_strips:
            assert val <= Fr(n, D)
            stats["strip"] += 1
        # zero-mass normalisation and ratio formula (Section 2)
        y0 = list(y); y0[0] -= sum(y)
        check_dual(cls, f, y0, val, N)
        if val > 0:
            pos = sum(v for v in y0 if v > 0)
            P = {x: y0[x] / pos for x in range(N) if y0[x] > 0}
            Q = {x: -y0[x] / pos for x in range(N) if y0[x] < 0}
            assert dist(cls, P, Q) == 0 and dist(cls, Q, P) > 0
            assert (E(P, f) - E(Q, f)) / dist(cls, Q, P) == val
            stats["sym"] += 1
        ones = [x for x in range(N) if f[x]]; zeros = [x for x in range(N) if not f[x]]
        allx = list(range(N))
        for _ in range(40):
            # robust corollary, arbitrary P, N
            if random.random() < 0.5:
                P = rand_dist(allx); Q = rand_dist(allx)
            else:
                P = rand_dist(ones); Q = rand_dist(zeros)
            al = dist(cls, P, Q); be = dist(cls, Q, P)
            if al + be > 0:
                bound = (E(P, f) - E(Q, f) - al) / (al + be)
                assert bound <= val, (bound, val)
                stats["cor"] += 1
                if bound == val and val > 0:
                    stats["cor_tight"] += 1
                if val > 0:
                    best_ratio = max(best_ratio, bound / val)
            # chain (Section 3)
            M = random.randint(1, 5)
            Ps = [rand_dist(ones) for _ in range(M)]; Qs = [rand_dist(zeros) for _ in range(M)]
            Ee = sum(dist(cls, Ps[i], Qs[i]) for i in range(M))
            Hh = sum(dist(cls, Qs[i], Ps[i + 1]) for i in range(M - 1))
            assert (M - Ee) / (1 + Ee + Hh) <= val
            stats["chain"] += 1
            # Section 4 inequalities, opposite supports, strips in the class
            if with_strips:
                P = rand_dist(ones); Q = rand_dist(zeros)
                al = dist(cls, P, Q); be = dist(cls, Q, P)
                EW = lambda d: sum(p * wt(x) for x, p in d.items())
                assert EW(Q) - EW(P) >= D - (n + D) * al
                assert D <= n * be + (n + D) * al
    print("T6 n = 4, 60 classes (16 monomials + 4 random monotone, half of them with the strip functions): "
          "LP solved exactly, dual feasible, %d with Lambda > 0; zero-mass witness and ratio formula on %d; "
          "robust corollary on %d pairs (equality %d times, best bound/Lambda = %s); chain bound on %d chains"
          % (stats["posLambda"], stats["sym"], stats["cor"], stats["cor_tight"], best_ratio, stats["chain"]))
    print("T7 strip identity sum_w g_w = |x| + D f for D = 1, 2; Lambda <= n/D on %d classes containing the "
          "strips; both inequalities of Section 4" % stats["strip"])


# ---------------------------------------------------------------- T8
def t8():
    res = []
    for m, k in ((5, 3), (5, 4), (6, 3), (6, 4), (6, 5)):
        pairs = list(itertools.combinations(range(m), 2))
        p = k * (k - 1) // 2
        ksets = [[pairs.index(e) for e in itertools.combinations(S, 2)]
                 for S in itertools.combinations(range(m), k)]
        kmasks = [sum(1 << i for i in s) for s in ksets]
        accepted_free = 0; minedges = None; rejected_free_low = 0
        for g in range(1 << len(pairs)):
            deg = [0] * m
            for i, (u, v) in enumerate(pairs):
                if g >> i & 1:
                    deg[u] += 1; deg[v] += 1
            marked = [d >= k - 1 for d in deg]
            cnt = sum(1 for i, (u, v) in enumerate(pairs) if g >> i & 1 and marked[u] and marked[v])
            acc = cnt >= p
            has = any(g & mk == mk for mk in kmasks)
            if has:
                assert acc
            elif acc:
                accepted_free += 1
                e = bin(g).count("1")
                assert 2 * e >= 2 * p + (k - 1)
                minedges = e if minedges is None else min(minedges, e)
        res.append((m, k, accepted_free, minedges, p))
    for (m, k, af, me, p) in res:
        print("T8 m = %d, k = %d: G accepts all graphs with a k-clique; %d clique-free graphs accepted, "
              "minimum number of edges %s (bound p + (k-1)/2 = %s)" % (m, k, af, me, p + (k - 1) / 2))


if __name__ == "__main__":
    t1_t2(); t3(); t4_t5(); t6_t7(); t8()
    print("ALL TESTS PASSED")
