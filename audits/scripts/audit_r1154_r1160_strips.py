#!/usr/bin/env python3
"""Audit run 67: MILESTONE_B_FILTERS_CLAUDE.md Sections 13 to 19 (rounds 1154 to 1160).
Modes: rl, slb, cnt, cnt2, deg, snc, msc, dsl.  Standard library only."""
import sys, random, itertools
from math import comb, ceil, floor, log2

def pc(x): return bin(x).count("1")

# ---------- rl: Lemma RL, the proof's instance for t = w+1 and t = w+2, and the repaired instance
def glue_exists(n, w, f, Dw, G, J):
    pts = [x for x in range(1 << n) if pc(x) in (w, w + 1)]
    def gen(x): return (pc(x), Dw(x)) + tuple(G(x | (1 << j)) for j in J)
    P = [gen(x) for x in pts if f(x)]; N = [gen(x) for x in pts if not f(x)]
    return not any(all(a <= b for a, b in zip(p, q)) for p in P for q in N)

def mode_rl():
    for n, w in ((6, 2), (7, 2), (7, 3)):
        k, l = n - 1, n - 2
        u = (1 << w) - 1; i = 0
        v = (u & ~1) | (1 << k) | (1 << l)
        J = [j for j in range(n) if j not in (k, l)]
        f1 = lambda x: int(x & u == u)
        f2 = lambda x: int(x & u == u or (x & v == v and x != v))
        for name, f in (("up(u)", f1), ("up(u) or strict-up(v)", f2)):
            for t in (w + 1, w + 2, w + 3):
                # admissible adversary: G = f on [w+1,t], 0 below, 1 above; D_w = f on slice w, 1 above, 0 below
                G = lambda x, f=f, t=t: 0 if pc(x) <= w else (f(x) if pc(x) <= t else 1)
                Dw = lambda x, f=f: 0 if pc(x) < w else (f(x) if pc(x) == w else 1)
                print("rl n=%d w=%d t=%d f=%-22s gluing exists: %s" % (n, w, t, name, glue_exists(n, w, f, Dw, G, J)))

# ---------- slb: the claim r < b <= 2r+1 and the number of strips
def mode_slb():
    bad = []; worst = 0
    for N in range(2, 300):
        for r in range(1, 40):
            n = N * r; t = floor(log2(N)); b = ceil(n / (2 ** t - 1))
            K = ceil((n + 1) / b)
            assert K <= 2 ** t and b > r, (N, r)
            assert b <= 3 * r
            if b > 2 * r + 1: bad.append((N, r, b))
    print("slb: strips <= 2^t and r < b <= 3r always; b <= 2r+1 fails in %d cases, e.g. %s; all failing N: %s"
          % (len(bad), bad[:4], sorted({x[0] for x in bad})[:12]))

# ---------- cnt: Lemma CNT
def mode_cnt():
    def bound(n, w):
        best = 0
        for s in range(1, w + 2):
            num = s
            for i in range(s - 1): num *= (w - i)
            den = 1
            for i in range(s): den *= (n - i)
            best = max(best, num / den)
        return 1 / best
    print("cnt averaging bounds:", ["%d,%d: %.1f" % (n, w, bound(n, w)) for n, w in
          ((100, 50), (100, 80), (100, 95), (1000, 500), (1000, 900), (1000, 990), (5, 2), (6, 3), (6, 4), (7, 5))])
    # the adversarial instance: counts at u and v
    random.seed(1); chk = 0
    for _ in range(3000):
        n = random.randint(4, 7); w = random.randint(1, n - 2); t = random.randint(w + 1, n)
        subs = [x for x in range(1, 1 << n)]
        F = random.sample(subs, random.randint(1, 8))
        us = [x for x in range(1 << n) if pc(x) == w]; vs = [x for x in range(1 << n) if pc(x) == w + 1]
        u = random.choice(us); v = random.choice([y for y in vs if y & u != u])
        f = lambda x: int(x & u == u or (x & v == v and x != v))
        G = lambda x: 0 if pc(x) <= w else (f(x) if pc(x) <= t else 1)
        c = lambda x: sum(1 for B in F if B & x == B)
        assert sum(G(u | B) for B in F) <= len(F) - c(u)
        assert sum(G(v | B) for B in F) == len(F) - c(v)
        chk += 1
    print("cnt adversarial counts: %d random instances consistent with the proof" % chk)
    # does 'c(u) < c(v) for all u not contained in v' imply max c(slice w) < min c(slice w+1)?  exhaustive n = 4
    for n, w in ((4, 1), (4, 2), (5, 1), (5, 2), (5, 3)):
        us = [x for x in range(1 << n) if pc(x) == w]; vs = [x for x in range(1 << n) if pc(x) == w + 1]
        cand = [x for x in range(1, 1 << n) if pc(x) <= w + 1]
        cnt = ok = viol = 0
        rng = random.Random(7)
        if len(cand) <= 14: fams = (m for m in range(1 << len(cand)))
        else: fams = (rng.getrandbits(len(cand)) & rng.getrandbits(len(cand)) for _ in range(300000))
        for m in fams:
            F = [cand[i] for i in range(len(cand)) if m >> i & 1]
            cu = {u: sum(1 for B in F if B & u == B) for u in us}
            cv = {v: sum(1 for B in F if B & v == B) for v in vs}
            cnt += 1
            if all(cu[u] < cv[v] for u in us for v in vs if v & u != u):
                ok += 1
                if max(cu.values()) >= min(cv.values()): viol += 1
        print("cnt n=%d w=%d: %d families, %d satisfy the pairwise condition, %d of these violate max < min" % (n, w, cnt, ok, viol))

# ---------- cnt2: exhaustive n = 4: valid schemes never violate max c(slice w) < min c(slice w+1)
def mode_cnt2():
    n, w, t = 4, 2, 3
    pts = range(1 << n)
    def monos():
        out = set()
        subsets = list(pts)
        def up(gens): return tuple(int(any(x & g == g for g in gens)) for x in pts)
        for k in range(0, 7):
            for gens in itertools.combinations(subsets, k):
                out.add(up(gens))
        return out
    M = monos(); assert len(M) == 168
    us = [x for x in pts if pc(x) == w]; vs = [x for x in pts if pc(x) == w + 1]
    cand = [x for x in range(1, 1 << n) if pc(x) <= w + 1]
    bySlice = {}
    for G in M: bySlice.setdefault(tuple(G[v] for v in vs), []).append(G)
    found = 0
    for m in range(1 << len(cand)):
        F = [cand[i] for i in range(len(cand)) if m >> i & 1]
        cu = {u: sum(1 for B in F if B & u == B) for u in us}; cv = {v: sum(1 for B in F if B & v == B) for v in vs}
        if not all(cu[u] < cv[v] for u in us for v in vs if v & u != u): continue
        if max(cu.values()) < min(cv.values()): continue
        for theta in range(1, len(F) + 1):
            ok = True
            for f in M:
                for G in bySlice[tuple(f[v] for v in vs)]:
                    for u in us:
                        if f[u] and sum(G[u | B] for B in F) < theta: ok = False; break
                    if ok:
                        for v in vs:
                            if not f[v] and sum(G[v | B] for B in F) >= theta: ok = False; break
                    if not ok: break
                if not ok: break
            if ok:
                found += 1
                if found <= 2: print("valid Z with max c(slice w) >= min c(slice w+1):", [bin(B) for B in F], "theta", theta, cu, cv)
    print("cnt2 n=4 w=2 t=3: families with a valid (F, theta) for every monotone f and every monotone G (= f on slice 3) that violate max < min:", found)

# ---------- deg: Lemma DEG with a monotone-only adversary, and with the sandwich
def mode_deg():
    n = 5; pts = range(1 << n)
    for k in range(1, n + 1):
        f = lambda x: int(pc(x) >= k)
        consts = []
        for v in range(n + 1):
            # adversary: maximal monotone extension below slice v, minimal above
            def D(x, v=v):
                if pc(x) == v: return f(x)
                if pc(x) < v: return int(all(f(y) for y in pts if pc(y) == v and y & x == x))
                return int(any(f(y) for y in pts if pc(y) == v and y & x == y))
            assert all(D(x) <= D(y) for x in pts for y in pts if x & y == x)
            vals = {D(x) for x in pts}; consts.append(len(vals) == 1)
        print("deg: f = Th_%d, n = %d: every D_v (max extension below, min above) is constant: %s" % (k, n, all(consts)))
    random.seed(3); tested = 0
    for _ in range(200):
        mins = [random.getrandbits(n) | 1 << random.randrange(n) for _ in range(random.randint(1, 4))]
        f = lambda x: int(any(x & m == m for m in mins))
        for i in range(n):
            ys = [y for y in pts if not y >> i & 1 and not f(y) and f(y | 1 << i)]
            if not ys: continue
            y = random.choice(ys); v = pc(y) + 1
            # sandwich adversary, random admissible: D = f on slice v, random monotone between 0 and f below, f and 1 above
            for choice in (0, 1):
                D = lambda x: f(x) if pc(x) == v else (0 if pc(x) < v else 1) if choice == 0 else f(x)
                assert D(y) == 0 and D(y | 1 << i) == 1
                tested += 1
    print("deg: with the sandwich (D_v <= f below, >= f above), g_i = x_i in %d cases" % tested)

# ---------- snc: breakpoints of symmetric-NOT circuits
def rand_mono(vars_, depth, rng):
    if depth == 0 or rng.random() < 0.2: return ("v", rng.choice(vars_))
    return (rng.choice("ao"), rand_mono(vars_, depth - 1, rng), rand_mono(vars_, depth - 1, rng))
def ev(e, env):
    if e[0] == "v": return env[e[1]]
    a, b = ev(e[1], env), ev(e[2], env)
    return a & b if e[0] == "a" else a | b
def mode_snc():
    rng = random.Random(5); worst = {}
    for _ in range(4000):
        n = rng.choice((20, 60)); t = rng.randint(1, 5)
        ths = [rng.randint(1, n) for _ in range(8)]
        qs = [rand_mono(["T%d" % a for a in range(8)] + ["z%d" % j for j in range(i)], 5, rng) for i in range(t)]
        prev = None; br = 0
        for wt in range(n + 1):
            env = {"T%d" % a: int(wt >= ths[a]) for a in range(8)}
            z = []
            for i in range(t):
                zi = 1 - ev(qs[i], env); env["z%d" % i] = zi; z.append(zi)
            if prev is not None and z != prev: br += 1
            prev = z
        assert br <= 2 ** t - 1
        worst[t] = max(worst.get(t, 0), br)
    print("snc: max number of breakpoints by t (bound 2^t - 1):", sorted(worst.items()))

# ---------- msc: Theorem MSC, counterexample for a general poset and test of the repaired statement
def mode_msc():
    # counterexample: n = 2, x = (x1, x2), Sigma = chain 00 < 01 < 10 < 11 (a linear extension), sigma = identity
    order = [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert all(order.index(a) <= order.index(b) for a in order for b in order if a[0] <= b[0] and a[1] <= b[1])
    cell = [order.index(x) for x in order if x[1] == 1]   # NOT input q_1 = x2: cell {z_1 = 0}
    print("msc counterexample (chain 00 < 01 < 10 < 11, q_1 = x2): cell positions", cell,
          "-> convex" if cell == list(range(cell[0], cell[-1] + 1)) else "-> NOT convex")
    # repaired statement: sigma(x) = (|x_A|, |x_B|, x_last) ordered by the transitive closure of witnessed pairs.
    rng = random.Random(11); n = 7; A = 0b0000111; B = 0b0111000; C = 0b1000000
    sig = lambda x: (pc(x & A), pc(x & B), pc(x & C))
    img = sorted({sig(x) for x in range(1 << n)})
    trip = 0; viol = 0
    for _ in range(3000):
        t = rng.randint(1, 4)
        names = ["a%d" % i for i in (1, 2, 3)] + ["b%d" % i for i in (1, 2, 3)] + ["c1"]
        qs = [rand_mono(names + ["z%d" % j for j in range(i)], 4, rng) for i in range(t)]
        def z(s):
            env = {"a%d" % i: int(s[0] >= i) for i in (1, 2, 3)}; env.update({"b%d" % i: int(s[1] >= i) for i in (1, 2, 3)})
            env["c1"] = s[2]; out = []
            for i in range(t):
                zi = 1 - ev(qs[i], env); env["z%d" % i] = zi; out.append(zi)
            return tuple(out)
        zz = {s: z(s) for s in img}
        for s1 in img:
            for s3 in img:
                if zz[s1] == zz[s3] and all(a <= b for a, b in zip(s1, s3)):
                    for s2 in img:
                        if all(a <= b for a, b in zip(s1, s2)) and all(a <= b for a, b in zip(s2, s3)):
                            trip += 1; viol += zz[s2] != zz[s1]
    print("msc repaired (componentwise order on block weights, every relation witnessed): %d triples, %d violations" % (trip, viol))

# ---------- dsl: Lemmas DSL and SL-DEG on K_4 and K_5
def mode_dsl():
    rng = random.Random(2); tot = 0; cells = 0
    for m in (4, 5):
        E = list(itertools.combinations(range(m), 2)); ne = len(E)
        star = [[i for i, e in enumerate(E) if u in e] for u in range(m)]
        def rand_h(depth):
            if depth == 0 or rng.random() < 0.15: return ("lit", rng.randrange(ne), rng.random() < 0.5)
            return (rng.choice("ao"), rand_h(depth - 1), rand_h(depth - 1))
        def evh(e, x, neg):
            if e[0] == "lit": return neg(e[1], x) if e[2] else x >> e[1] & 1
            a, b = evh(e[1], x, neg), evh(e[2], x, neg)
            return a & b if e[0] == "a" else a | b
        graphs = range(1 << ne)
        degs = {x: tuple(sum(x >> i & 1 for i in star[u]) for u in range(m)) for x in graphs}
        seqs = sorted(set(degs.values()))
        for _ in range(12 if m == 4 else 3):
            h = rand_h(6)
            true_neg = lambda i, x: 1 - (x >> i & 1)
            hv = [evh(h, x, true_neg) for x in graphs]
            for d in (seqs if m == 4 else rng.sample(seqs, 25)):
                def neg(i, x):
                    u = E[i][0]
                    return int(sum(x >> j & 1 for j in star[u] if j != i) >= d[u])
                cv = [evh(h, x, neg) for x in graphs]
                assert all(cv[x] == hv[x] for x in graphs if degs[x] == d)
                # monotone (check along single-edge additions)
                assert all(cv[x] <= cv[x | 1 << i] for x in graphs for i in range(ne))
                # the function g of SL-DEG
                g = lambda x: int(any(degs[x][v] >= d[v] + 1 for v in range(m)) or
                                  (all(degs[x][v] >= d[v] for v in range(m)) and cv[x]))
                for x in graphs:
                    exceeds = any(degs[x][v] > d[v] for v in range(m))
                    assert g(x) == int(exceeds or (degs[x] == d and hv[x]))
                cells += 1
            tot += 1
    print("dsl: %d random circuits with negated literals, %d (circuit, degree sequence) cells: C' = h on the cell, C' monotone, g as claimed" % (tot, cells))

if __name__ == "__main__":
    for md in sys.argv[1:] or ["rl", "slb", "cnt", "cnt2", "deg", "snc", "msc", "dsl"]:
        globals()["mode_" + md]()
