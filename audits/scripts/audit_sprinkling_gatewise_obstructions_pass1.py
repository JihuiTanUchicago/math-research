#!/usr/bin/env python3
"""Audit pass 1 of proofs/MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md (ChatGPT round 25).
Standard library only; exact enumeration (Fractions) of the critical-edge law Q0 at fixed p on tiny matrices.
Run: python3 <this file>   (about 20 s)."""
import random, itertools
from fractions import Fraction as Fr
from collections import defaultdict

rnd = random.Random(25)
def par(x): return bin(x).count("1") & 1
def wt(x): return bin(x).count("1")
def rank(vs):
    vs = list(vs); r = 0
    while vs:
        v = vs.pop()
        if v:
            r += 1; low = v & -v
            vs = [w ^ v if w & low else w for w in vs]
    return r

ODD = [x for x in range(16) if par(x)]      # r = 8 columns in F_2^4, every 3 independent, some 4 dependent

def law_Q0(cols, k, p):
    """list of (e, U, X, weight): e uniform, u uniform with u.M_e = 1, X a p-thinning of H_u; plus success flag"""
    r = len(cols); out = []
    for e in range(r):
        us = [u for u in range(1 << k) if par(u & cols[e])]
        for u in us:
            U = sum(1 << i for i in range(r) if par(u & cols[i]))
            H = [i for i in range(r) if not U >> i & 1]
            for sub in range(1 << len(H)):
                X = sum(1 << H[j] for j in range(len(H)) if sub >> j & 1)
                w = Fr(1, r * len(us)) * p ** wt(X) * (1 - p) ** (len(H) - wt(X))
                succ = rank([cols[i] for i in H if X >> i & 1]) == k - 1
                out.append((e, U, X, w, succ))
    return out

def rand_monotone(r, lo=1, hi=4):
    g = [0] * (1 << r)
    for _ in range(rnd.randint(lo, hi)):
        m = 0
        for i in rnd.sample(range(r), rnd.randint(1, min(r, 4))): m |= 1 << i
        for x in range(1 << r):
            if x & m == m: g[x] = 1
    return g

def rand_matrix(k, r):
    while True:
        cols = [rnd.randrange(1, 1 << k) for _ in range(r)]
        if rank(cols) == k: return cols

# ---------- T1: Section 2 (conditional independence given e = i; density integration given e = i) ----------
def T1():
    cols, k, r, t = ODD, 4, 8, 3
    L = law_Q0(cols, k, Fr(1, 3)); p = Fr(1, 3)
    n = 0; ctrl = 0
    for i in range(r):
        others = [j for j in range(r) if j != i]
        for size, control in ((t - 1, False), (t, True)):
            for T in itertools.combinations(others, size):
                Tm = sum(1 << j for j in T)
                cnt = defaultdict(Fr); tot = Fr(0)
                for e, U, X, w, s in L:
                    if e == i:
                        avail = ~U & ~X & Tm            # availability indicators [j in H_u \ X]
                        cnt[avail] += w; tot += w
                ok = all(cnt[a] / tot == ((1 - p) / 2) ** wt(a) * (1 - (1 - p) / 2) ** (size - wt(a))
                         for a in range(1 << r) if a & ~Tm == 0)
                if control: ctrl += not ok
                else:
                    assert ok; n += 1
    assert ctrl > 0
    # density integration conditional on e = i: 4 int (E[h(Z) - h(X) | e=i, p]) dp <= 4q, Z a (p+(1-p)q)-thinning
    mx = 0.0; m = 0
    for _ in range(12):
        h = rand_monotone(r); i = rnd.randrange(r); q = rnd.choice((0.05, 0.2, 0.5))
        us = [u for u in range(1 << k) if par(u & cols[i])]
        def F(u, v):
            H = [j for j in range(r) if not par(u & cols[j])]; s = 0.0
            for sub in range(1 << len(H)):
                X = sum(1 << H[j] for j in range(len(H)) if sub >> j & 1)
                if h[X]: s += v ** wt(X) * (1 - v) ** (len(H) - wt(X))
            return s
        N = 16; hh = 0.25 / N; acc = 0.0
        for jj in range(N + 1):
            pp = 0.25 + jj * hh; c = 1 if jj in (0, N) else (4 if jj % 2 else 2)
            acc += c * sum(F(u, pp + (1 - pp) * q) - F(u, pp) for u in us) / len(us)
        val = 4 * hh / 3 * acc
        assert val <= 4 * q + 1e-9; mx = max(mx, val / (4 * q)); m += 1
    print("T1 given e = i the availability indicators on any t-1 = 2 other columns are independent Bernoulli((1-p)/2): %d (i, set) cases exact; on t = 3 other columns this fails in %d cases (control); E[h(Z)-h(X) | e=i] <= 4q: %d cases, max ratio %.3f" % (n, ctrl, m, mx))

# ---------- T2: Section 3 ----------
def T2():
    n = 0
    for trial in range(6):
        if trial == 0: cols, k = ODD, 4
        else: cols, k = rand_matrix(3, 7), 3
        r = len(cols); p = rnd.choice((Fr(1, 4), Fr(1, 3), Fr(1, 2)))
        L = [x for x in law_Q0(cols, k, p)]
        ps = sum(w for e, U, X, w, s in L if s)
        fail = [1 - sum(w for e, U, X, w, s in L if s and e == i) * r for i in range(r)]
        delta = max(fail)
        hs = [rand_monotone(r) for _ in range(r)]
        tot = Fr(0); eps = Fr(0)
        for i in range(r):
            for e, U, X, w, s in L:
                assert ((X | 1 << e) >> i & 1) - (X >> i & 1) == (e == i)        # Delta a_i = 1[e = i]
            pe = sum(w for e, U, X, w, s in L if s and e == i) / ps
            assert (1 - delta) / r <= pe and (delta == 1 or pe <= 1 / (r * (1 - delta)))
            h = hs[i]
            ell = sum(w * max(0, (e == i) - (h[X | 1 << e] - h[X])) for e, U, X, w, s in L if s) / ps
            ci = sum(w * (h[X | 1 << e] - h[X]) for e, U, X, w, s in L if s and e == i) / ps / pe
            assert ell == pe * (1 - ci)
            eps = max(eps, ci); tot += ell
        assert tot >= 1 - eps; n += 1
    # exact-representation obstruction
    m = 0; acc = 0
    r = 6
    for _ in range(3000):
        J = rnd.randint(1, 4); w = rnd.randint(1, 2); gs = []
        for j in range(J):
            B = rnd.sample(range(r), rnd.randint(w + 2, r)); Bm = sum(1 << b for b in B)
            a = rnd.randint(0, len(B)); b = min(len(B), a + rnd.randint(0, w - 1))
            base = rand_monotone(r)
            gs.append([0 if wt(x & Bm) < a else 1 if wt(x & Bm) > b else base[x] for x in range(1 << r)])
            # monotone: guards and a monotone base
        G = rand_monotone(J, 1, 2) if rnd.random() < 0.9 else [1] * (1 << J)
        h = [G[sum(gs[j][x] << j for j in range(J))] for x in range(1 << r)]
        assert all(h[x] <= h[x | 1 << i] for x in range(1 << r) for i in range(r))
        for i in range(r):
            if h[1 << i]:
                acc += 1
                assert h[(1 << r) - 1 - (1 << i)] == 1, "obstruction"
        m += 1
    print("T2 Delta a_i = 1[e=i]; conditioned marginal of e in [(1-delta)/r, 1/(r(1-delta))]; ell_i = Pr[e=i](1 - Pr[Delta h_i = 1 | e=i]) and sum ell_i >= 1 - eps exactly: %d laws OK; exact-representation obstruction: %d random compositions (r = 6, |B_j| >= w+2), h({i}) = 1 implies h([r]-{i}) = 1 in all %d accepting cases" % (n, m, acc))

# ---------- T3: Section 4 ----------
def T3():
    n = 0
    for trial in range(5):
        if trial == 0: cols, k = ODD, 4
        else:
            while True:
                cols, k = rand_matrix(3, 7), 3
                if len(set(cols)) == 7: break       # pairwise independent columns
        r = len(cols)
        for p in (Fr(1, 4), Fr(1, 3), Fr(1, 2)):
            L = law_Q0(cols, k, p)
            for i, j in itertools.combinations(range(r), 2):
                d = lambda f: sum(w * (f(X | 1 << e) - f(X)) for e, U, X, w, s in L)
                assert d(lambda x: x >> i & 1) == Fr(1, r)
                assert d(lambda x: x >> i & x >> j & 1) == 2 * (p / 2) / r
                assert d(lambda x: (x >> i | x >> j) & 1) == 2 * (1 - p / 2) / r
                n += 1
    # average of p/2 over p uniform on [1/4, 1/2] is 3/16
    assert Fr(1, 2) * (Fr(1, 4) + Fr(1, 2)) / 2 == Fr(3, 16)
    assert Fr(1) - Fr(3, 8) == Fr(5, 8) and Fr(13, 8) - 1 == Fr(5, 8)
    # singleton law: OR of all leaves versus all leaves replaced by x_1
    r = 9; assert sum(Fr(1, r) * 1 for e in range(r)) == 1 and sum(Fr(1, r) * (e == 0) for e in range(r)) == Fr(1, r)
    print("T3 d0(x_i) = 1/r, d0(x_i AND x_j) = p/r, d0(x_i OR x_j) = (2-p)/r at fixed p (so 3/(8r), 13/(8r) after averaging p; losses 5/(8r)): %d (matrix, p, pair) cases exact" % n)

# ---------- T4: Section 5 ----------
def T4():
    cols, k, r = rand_matrix(3, 6), 3, 6
    L = [x for x in law_Q0(cols, k, Fr(1, 3)) if x[4]]        # success-conditioned (unnormalised weights)
    tot = sum(x[3] for x in L)
    n = 0; tele = 0; sw = 0
    for _ in range(150):
        gates = [("in", i) for i in range(r)]
        for _ in range(rnd.randint(4, 10)):
            gates.append((rnd.choice(("and", "or")), rnd.randrange(len(gates)), rnd.randrange(len(gates))))
        G = len(gates)
        def ev(x, repl):
            """repl: dict gate -> truth table (function of x) or constant"""
            v = []
            for idx, gt in enumerate(gates):
                if idx in repl: v.append(repl[idx] if isinstance(repl[idx], int) else repl[idx][x])
                elif gt[0] == "in": v.append(x >> gt[1] & 1)
                elif gt[0] == "and": v.append(v[gt[1]] & v[gt[2]])
                else: v.append(v[gt[1]] | v[gt[2]])
            return v
        d = lambda f: sum(w * (f(X | 1 << e) - f(X)) for e, U, X, w, s in L) / tot
        repl = {}; order = rnd.sample(range(r, G - 1), min(3, G - 1 - r)) if G - 1 > r else []
        d_start = d(lambda x: ev(x, {})[-1]); total_loss = Fr(0)
        for v in order:
            a = [ev(x, repl)[v] for x in range(1 << r)]           # current function of gate v in the hybrid
            b = rand_monotone(r)
            Q0 = [ev(x, {**repl, v: 0})[-1] for x in range(1 << r)]
            Q1 = [ev(x, {**repl, v: 1})[-1] for x in range(1 << r)]
            I = [Q1[x] - Q0[x] for x in range(1 << r)]
            assert min(I) >= 0
            before = [ev(x, repl)[-1] for x in range(1 << r)]
            after = [ev(x, {**repl, v: b})[-1] for x in range(1 << r)]
            assert all(before[x] == Q0[x] + I[x] * a[x] and after[x] == Q0[x] + I[x] * b[x] for x in range(1 << r))
            loss = d(lambda x: before[x]) - d(lambda x: after[x])
            f4 = f5 = t11 = Fr(0); psw = Fr(0)
            for e, U, X, w, s in L:
                Y = X | 1 << e
                f4 += w * (I[Y] * (a[Y] - b[Y]) - I[X] * (a[X] - b[X]))
                da = a[Y] - a[X]; db = b[Y] - b[X]
                if I[X] and I[Y]: f5 += w * (da - db); t11 += w * (da - db)
                elif I[Y]: f5 += w * (a[Y] - b[Y]); assert Q1[X] == 0 and Q1[Y] == 1
                elif I[X]: f5 += w * (b[X] - a[X]); assert Q0[X] == 0 and Q0[Y] == 1
                psw += w * (I[X] != I[Y])
                # product rules with c = b as a second function
                assert (a[Y] & b[Y]) - (a[X] & b[X]) == b[Y] * da + a[X] * db
                assert (a[Y] | b[Y]) - (a[X] | b[X]) == (1 - b[Y]) * da + (1 - a[X]) * db
            dq = d(lambda x: Q0[x]) + d(lambda x: Q1[x])
            assert loss == f4 / tot == f5 / tot, "(4), (5)"
            assert psw / tot <= dq and loss <= t11 / tot + dq, "(6)"
            sw += psw > 0; total_loss += loss; repl[v] = b; n += 1
        assert total_loss == d_start - d(lambda x: ev(x, repl)[-1]); tele += 1
    print("T4 context identity Q = Q0 + I z with fan-out, (4) = (5) = exact loss, switching states force an increase of Q1 resp. Q0, Pr[I_X != I_Y] <= d(Q0)+d(Q1), (6), product rules: %d replacements on random DAGs under the success-conditioned law (context switches with positive probability in %d); telescoping over %d replacement sequences exact" % (n, sw, tele))

# ---------- T5: Section 6 ----------
def T5():
    r = 7; n = 0
    cols, k = rand_matrix(3, r), 3
    L = [x for x in law_Q0(cols, k, Fr(1, 3)) if x[4]]; tot = sum(x[3] for x in L)
    d = lambda f: sum(w * (f[X | 1 << e] - f[X]) for e, U, X, w, s in L) / tot
    def S(a, b, h): return [0 if wt(x) < a else 1 if wt(x) > b else h[x] for x in range(1 << r)]
    for _ in range(40):
        h1, h2 = rand_monotone(r), rand_monotone(r); w = rnd.randint(1, 4)
        a = rnd.randint(-2, r); b = a + w - 1
        s1, s2 = S(a, b, h1), S(a, b, h2)
        assert S(a, b, [x & y for x, y in zip(h1, h2)]) == [x & y for x, y in zip(s1, s2)]
        assert S(a, b, [x | y for x, y in zip(h1, h2)]) == [x | y for x, y in zip(s1, s2)]
        assert S(a, b, h1) == S(max(a, 0), min(b, r), h1)                  # clipping changes nothing
        strips = [S(st, st + w - 1, h1) for st in range(1 - w, r + 1)]
        assert len(strips) == r + w
        assert all(sum(s[x] for s in strips) == wt(x) + w * h1[x] for x in range(1 << r))
        assert sum(d(s) for s in strips) / (r + w) == (1 + w * d(h1)) / (r + w)
        n += 1
    print("T5 S_{a,b}(h1 op h2) = S_{a,b}(h1) op S_{a,b}(h2); sum over the r+w starts = |x| + w h(x) on the whole cube; clipped strips are the same functions; averaged discrepancy = (1 + w d(h))/(r+w) exactly under the success-conditioned law: %d cases OK" % n)

T1(); T2(); T3(); T4(); T5()
print("ALL TESTS PASSED")
