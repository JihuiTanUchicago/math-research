#!/usr/bin/env python3
"""Audit run 253, pass 1: proofs/MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR_CHATGPT.md (round 26).

Standard library only.
T1 Section 2b: on random fan-in-two monotone DAGs with a random vertex set S, the recorded boundary truth
   tables (at most 2b + 1, each on 2^b boundary assignments) determine the exact cofactor on the inputs of a
   union V of components of G - S: the reconstruction in topological order is implemented literally and
   compared with the circuit for every outside assignment and every local input. Control: without the
   tables of the outside predecessors the cofactor is not determined.
T2 Section 2a: next-fit packing uses at most 2 r / t + 1 bins.
T3 Section 3: centroid bag of a tree decomposition (random partial 2-trees with random input weights).
T4 Section 4: all 2^m pivotal sets at x = 0 (b = 2, 3, 4).
T5 Section 5: telescoping of positive parts; deterministic core of the Lemma (a), (b) on random strip
   compositions; E[x_i(X)] = (1 - 1/r) 3/16 on the toy matrix (exact).
T6 Section 6: d0(x_i) = 1/r, d0(x_i AND x_j) = 3/(8r), outputs of the hybrid schedule, switching
   probabilities 13/(16r) and 3/(16r) (exact, toy matrix with t = 3).
"""
import itertools, math, random
from fractions import Fraction as Fr

random.seed(2534)
pc = lambda m: bin(m).count("1")


# ------------------------------------------------------------------ T1
def random_dag(n_in, n_gate):
    """vertices 0..n_in-1 inputs; gates (op, a, b) with a, b earlier vertices; output = last vertex."""
    gates = []
    for g in range(n_gate):
        v = n_in + g
        lo = max(0, v - 7)
        a, b = random.randrange(lo, v), random.randrange(lo, v)
        gates.append((random.choice("&|"), a, b))
    return gates


def evaluate(n_in, gates, x, cut=None):
    """cut: dict vertex -> forced value (formal boundary bits)."""
    val = []
    for i in range(n_in):
        val.append(cut[i] if cut and i in cut else x[i])
    for g, (op, a, b) in enumerate(gates):
        v = n_in + g
        if cut and v in cut:
            val.append(cut[v])
        else:
            val.append(val[a] & val[b] if op == "&" else val[a] | val[b])
    return val


def components(nv, edges, S):
    comp = {}
    adj = {v: [] for v in range(nv)}
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    c = 0
    for s in range(nv):
        if s in S or s in comp:
            continue
        stack = [s]; comp[s] = c
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if w not in S and w not in comp:
                    comp[w] = c; stack.append(w)
        c += 1
    return comp, c


n_checked = n_ctrl_fail = 0
max_ratio = 0
for trial in range(400):
    n_in, n_gate = random.randint(5, 8), random.randint(6, 14)
    gates = random_dag(n_in, n_gate)
    nv = n_in + n_gate
    out = nv - 1
    edges = [(a, n_in + g) for g, (_, a, b) in enumerate(gates)] + [(b, n_in + g) for g, (_, a, b) in enumerate(gates)]
    b = random.randint(1, 3)
    S = sorted(random.sample(range(nv), b))
    comp, nc = components(nv, edges, set(S))
    if nc == 0:
        continue
    chosen = set(random.sample(range(nc), random.randint(1, nc)))
    V = {v for v in comp if comp[v] in chosen}
    B = [i for i in range(n_in) if i in V]
    outside_inputs = [i for i in range(n_in) if i not in V]
    if not B:
        continue
    zs = list(itertools.product([0, 1], repeat=b))
    seen, seen_ctrl = {}, {}
    for xo in itertools.product([0, 1], repeat=len(outside_inputs)):
        x = [0] * n_in
        for i, vbit in zip(outside_inputs, xo):
            x[i] = vbit
        # record tables: evaluated in the cut circuit with the local inputs set to 0 (outside gates do not
        # depend on them)
        cutvals = [evaluate(n_in, gates, x, cut=dict(zip(S, z))) for z in zs]
        tables = []
        for s in S:
            if s < n_in:
                tables.append(("in", s, x[s]))
            else:
                _, a, bb = gates[s - n_in]
                for pred in (a, bb):
                    if pred not in V and pred not in S:
                        tables.append(("pred", s, pred, tuple(cv[pred] for cv in cutvals)))
        if out not in V and out not in S:
            tables.append(("out", tuple(cv[out] for cv in cutvals)))
        assert len(tables) <= 2 * b + 1
        key = tuple(tables)
        # outside gates in the cut circuit must not depend on the local input
        for xb in itertools.product([0, 1], repeat=len(B)):
            xx = list(x)
            for i, vbit in zip(B, xb):
                xx[i] = vbit
            for z_idx in (0, len(zs) - 1, random.randrange(len(zs))):
                cv = evaluate(n_in, gates, xx, cut=dict(zip(S, zs[z_idx])))
                assert all(cv[v] == cutvals[z_idx][v] for v in range(nv) if v not in V and v not in S)
        # reconstruction from the tables and x_B only
        cof = []
        tab = {(t[1], t[2]): t[3] for t in tables if t[0] == "pred"}
        tin = {t[1]: t[2] for t in tables if t[0] == "in"}
        tout = [t[1] for t in tables if t[0] == "out"]
        for xb in itertools.product([0, 1], repeat=len(B)):
            xloc = [0] * n_in
            for i, vbit in zip(B, xb):
                xloc[i] = vbit
            z = {}
            for s in S:                       # S sorted = topological order
                if s < n_in:
                    z[s] = tin[s]; continue
                op, a, bb = gates[s - n_in]
                # complete the boundary assignment with zeros for later separator vertices
                zfull = tuple(z.get(s2, 0) for s2 in S)
                vals = []
                for pred in (a, bb):
                    if pred in S:
                        vals.append(z[pred])
                    elif pred in V:
                        vals.append(evaluate(n_in, gates, xloc, cut=dict(zip(S, zfull)))[pred])
                    else:
                        vals.append(tab[(s, pred)][zs.index(zfull)])
                z[s] = vals[0] & vals[1] if op == "&" else vals[0] | vals[1]
            zfull = tuple(z[s2] for s2 in S)
            if out in S:
                o = z[out]
            elif out in V:
                o = evaluate(n_in, gates, xloc, cut=dict(zip(S, zfull)))[out]
            else:
                o = tout[0][zs.index(zfull)]
            xx = list(x)
            for i, vbit in zip(B, xb):
                xx[i] = vbit
            assert o == evaluate(n_in, gates, xx)[out]
            cof.append(o)
        cof = tuple(cof)
        assert seen.setdefault(key, cof) == cof
        ckey = tuple(t for t in tables if t[0] != "pred")
        if seen_ctrl.setdefault(ckey, cof) != cof:
            n_ctrl_fail += 1
    ncof = len(set(seen.values()))
    assert ncof <= len(seen) <= 2 ** ((2 * b + 1) * 2 ** b)
    n_checked += 1
assert n_ctrl_fail > 0
print(f"T1 ok: boundary tables determine the cofactor on {n_checked} random (DAG, S, V); "
      f"control without predecessor tables fails {n_ctrl_fail} times")

# ------------------------------------------------------------------ T2
for _ in range(20000):
    t = random.randint(1, 30)
    items = [random.randint(1, t) for _ in range(random.randint(1, 60))]
    r = sum(items)
    bins, cur = 1, 0
    for w in items:
        if cur + w > t:
            bins += 1; cur = w
        else:
            cur += w
    assert bins <= 2 * r / t + 1
print("T2 ok: next-fit packing uses at most 2 r / t + 1 bins (20000 random instances)")

# ------------------------------------------------------------------ T3
for _ in range(300):
    nv = random.randint(6, 40)
    # random 2-tree with its tree decomposition (bags of size 3), then delete random edges (partial 2-tree)
    edges = {(0, 1)}
    bags, tree = [], []
    owner = {(0, 1): None}
    for v in range(2, nv):
        a, bq = random.choice(sorted(edges))
        bags.append({a, bq, v})
        par = owner[(a, bq)]
        if par is not None:
            tree.append((par, len(bags) - 1))
        for e2 in ((a, bq), (a, v), (bq, v)):
            owner.setdefault(e2, len(bags) - 1)
        if owner[(a, bq)] is None:
            owner[(a, bq)] = len(bags) - 1
        edges |= {(a, v), (bq, v)}
    gedges = [e2 for e2 in edges if random.random() < .8]
    wt = [random.randint(0, 3) for _ in range(nv)]
    total = sum(wt)
    assign = {}
    for v in range(nv):
        assign[v] = next(i for i, bg in enumerate(bags) if v in bg)
    bw = [sum(wt[v] for v in range(nv) if assign[v] == i) for i in range(len(bags))]
    tadj = {i: [] for i in range(len(bags))}
    for a, bq in tree:
        tadj[a].append(bq); tadj[bq].append(a)
    def side_weights(c):
        res = []
        for nb in tadj[c]:
            seen = {c, nb}; stack = [nb]; s = 0
            while stack:
                y = stack.pop(); s += bw[y]
                for w2 in tadj[y]:
                    if w2 not in seen:
                        seen.add(w2); stack.append(w2)
            res.append(s)
        return res
    cent = next(c for c in range(len(bags)) if all(2 * s <= total for s in side_weights(c)))
    comp, nc = components(nv, gedges, bags[cent])
    for c in range(nc):
        assert 2 * sum(wt[v] for v in comp if comp[v] == c) <= total
print("T3 ok: centroid bag leaves components of at most half the input weight (300 partial 2-trees)")

# ------------------------------------------------------------------ T4
for b in (2, 3, 4):
    As = list(itertools.combinations(range(b), b // 2))
    m = len(As)
    assert m == math.comb(b, b // 2)
    def h(x, y):
        E = [any(x[a] and j in As[a] for a in range(m)) for j in range(b)]
        return int(any(y[a] and all(E[j] for j in As[a]) for a in range(m)))
    pivs = set()
    for y in itertools.product([0, 1], repeat=m):
        assert h([0] * m, y) == 0
        piv = tuple(h([int(a == c) for c in range(m)], y) for a in range(m))
        assert piv == y
        pivs.add(piv)
    assert len(pivs) == 2 ** m
print("T4 ok: Section 4 example, all 2^m pivotal sets at x = 0 for b = 2, 3, 4")

# ------------------------------------------------------------------ T5
for _ in range(20000):
    L = random.randint(1, 6)
    hx = sorted(random.randint(0, 1) for _ in range(L + 1))      # h_0(X) <= ... <= h_L(X)
    hy = sorted(random.randint(0, 1) for _ in range(L + 1))
    if any(a > c for a, c in zip(hx, hy)):                        # each h_j monotone: h_j(X) <= h_j(Y)
        continue
    pos = sum(max(0, (hy[j - 1] - hx[j - 1]) - (hy[j] - hx[j])) for j in range(1, L + 1))
    assert pos <= hx[L] - hx[0]

Rr = 11
FULLr = (1 << Rr) - 1
def rand_mono_fn():
    terms = [sum(1 << i for i in random.sample(range(Rr), random.randint(1, 4))) for _ in range(random.randint(1, 5))]
    return lambda x: any(x & tm == tm for tm in terms)
na = nb = 0
for trial in range(300):
    G = 1; J = random.randint(1, 4)
    strips = []
    for _ in range(J):
        Bm = sum(1 << i for i in random.sample(range(Rr), random.randint(6, Rr)))
        a = random.randint(0, pc(Bm)); bb = a                     # width w = 1 <= G
        strips.append((Bm, a, bb, rand_mono_fn()))
    outer = rand_mono_fn()
    def probe(x):
        return sum(1 << j for j, (Bm, a, bb, mf) in enumerate(strips)
                   if pc(x & Bm) > bb or (pc(x & Bm) >= a and mf(x)))
    def hval(x):
        pv = probe(x)
        return outer(pv | (FULLr ^ ((1 << J) - 1)) & 0)          # outer on the probe vector only
    vals = [hval(x) for x in range(1 << Rr)]
    assert all(vals[x] <= vals[x | 1 << i] for x in range(0, 1 << Rr, 7) for i in range(Rr))
    sparse_true = any(vals[x] for x in range(1 << Rr) if pc(x) <= G)
    cosparse_false = any(not vals[x] for x in range(1 << Rr) if Rr - pc(x) <= G)
    for x in range(1 << Rr):
        if sparse_true and all(pc(x & Bm) > 2 * G for Bm, *_ in strips):
            assert vals[x]; na += 1
        if cosparse_false and all(pc(Bm & ~x) > 2 * G for Bm, *_ in strips):
            assert not vals[x]; nb += 1
assert na > 0 and nb > 0
print(f"T5 ok: positive-part telescoping; deterministic core of Lemma (a), (b) on 300 strip compositions "
      f"({na} and {nb} typical points checked)")

# ------------------------------------------------------------------ T6 (toy matrix, t = 3, r = 8)
K, R = 4, 8
COLS = [1 | (x << 1) for x in range(8)]
dot = lambda u, c: pc(u & c) & 1
def expect(fn):
    """exact unconditioned E[fn(e, X)] : e uniform, u uniform with u.M_e = 1, p uniform on [1/4, 1/2]."""
    tot = Fr(0)
    for e in range(R):
        us = [u for u in range(1 << K) if dot(u, COLS[e])]
        for u in us:
            H = [i for i in range(R) if not dot(u, COLS[i])]
            for sel in itertools.product([0, 1], repeat=len(H)):
                X = sum(1 << i for i, s in zip(H, sel) if s)
                v = fn(e, X)
                if v:
                    k1, k0 = sum(sel), len(H) - sum(sel)
                    # 4 * int_{1/4}^{1/2} p^k1 (1-p)^k0 dp
                    integ = sum(Fr(math.comb(k0, j) * (-1) ** j, k1 + j + 1) *
                                (Fr(1, 2) ** (k1 + j + 1) - Fr(1, 4) ** (k1 + j + 1)) for j in range(k0 + 1))
                    tot += Fr(v) * 4 * integ / (R * len(us))
    return tot
xi = lambda X, i: X >> i & 1
for i, j in [(0, 1), (2, 5), (3, 7)]:
    assert expect(lambda e, X: xi(X, i)) == Fr(R - 1, R) * Fr(3, 16)
    assert expect(lambda e, X: xi(X | 1 << e, i) - xi(X, i)) == Fr(1, R)
    assert expect(lambda e, X: xi(X | 1 << e, i) * xi(X | 1 << e, j) - xi(X, i) * xi(X, j)) == Fr(3, 8 * R)
    assert expect(lambda e, X: int(e == i and not xi(X, j))) == Fr(13, 16 * R)
    assert expect(lambda e, X: int(e == j and xi(X, i))) == Fr(3, 16 * R)
    # signed loss of the replacement b_l : x_j -> x_i in the context Q(x, z) = x_i AND (x_j OR z)
    Q = lambda X, z: xi(X, i) & (xi(X, j) | z)
    loss = expect(lambda e, X: (Q(X | 1 << e, xi(X | 1 << e, j)) - Q(X, xi(X, j)))
                  - (Q(X | 1 << e, xi(X | 1 << e, i)) - Q(X, xi(X, i))))
    assert loss == Fr(-5, 8 * R)
# hybrid schedule: outputs alternate x_i AND x_j, x_i
for L in (2, 3, 4):
    a, bq = ["i"] * L, ["j"] * L
    def out_fn():
        tt = []
        for vi, vj in itertools.product([0, 1], repeat=2):
            val = {"i": vi, "j": vj}
            tt.append(int(any(val[a[l]] & val[bq[l]] for l in range(L))))
        return tuple(tt)
    AND, XI = (0, 0, 0, 1), (0, 0, 1, 1)
    seq = [out_fn()]
    for l in range(L):
        bq[l] = "i"; seq.append(out_fn())
        a[l] = "j"; seq.append(out_fn())
    assert seq == [AND] + [XI, AND] * L
print("T6 ok: E x_i(X), d0(x_i) = 1/r, d0(x_i x_j) = 3/(8r), switching probabilities, loss -5/(8r), hybrid outputs")
print("ALL TESTS PASSED")
