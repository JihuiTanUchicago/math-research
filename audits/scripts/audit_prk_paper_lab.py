#!/usr/bin/env python3
"""Audit run 182: Lemma 2.1 (constant-sum labelling) of papers/partition_rank_hardness.tex, tested as stated.
Random k-partite k-uniform hypergraphs (k = 2, 3, 4, 5) satisfying the hypothesis; labelling of the proof with a
random choice of the 'last' vertex of each M-edge and of the designated private vertex; checks: all edge sums
equal K, labels injective (globally, hence on each part), edge set an antichain. Also counts labels whose
coefficient of K lies outside {-1, 0, 1} (the proof's sentence about alpha), and runs the negative control:
hypergraphs violating the last hypothesis, where the labelling must fail to be injective at least sometimes."""
import random, itertools
def gen(k, rng, violate=False):
    parts = [[(i, j) for j in range(rng.randint(2, 4))] for i in range(k)]
    edges = set(); M = []
    pool = [list(p) for p in parts]
    for _ in range(rng.randint(0, 2)):
        if all(pool):
            e = tuple(pl.pop(rng.randrange(len(pl))) for pl in pool); M.append(e); edges.add(e)
    nxt = [len(p) for p in parts]
    for _ in range(rng.randint(1, 7)):
        e = [rng.choice(p) for p in parts]
        for i in rng.sample(range(k), rng.randint(1, 2) if k > 2 else 1):
            v = (i, nxt[i]); nxt[i] += 1; parts[i].append(v); e[i] = v   # new private vertex
        edges.add(tuple(e))
    edges = sorted(edges)
    deg = {}
    for e in edges:
        for v in e: deg[v] = deg.get(v, 0) + 1
    Mset = set(M)
    # hypothesis
    for e in edges:
        priv = [v for v in e if deg[v] == 1]
        if not priv and e not in Mset: return None
    bad = False
    for e in edges:
        for p in e:
            if deg[p] == 1:
                rest = set(e) - {p}
                if any(f != e and rest <= set(f) for f in edges): bad = True
    if bad != violate: return None
    return edges, M, deg
def label(k, edges, M, deg, rng):
    verts = sorted(set(v for e in edges for v in e)); N = len(verts); K = 4 ** (N + 5)
    lab = {}; ctr = [1]
    def fresh():
        ctr[0] += 1; return 4 ** (ctr[0] - 1)
    Mset = set(M)
    for e in M:
        last = rng.choice(e)
        for v in e:
            if v != last: lab[v] = fresh()
        lab[last] = K - sum(lab[v] for v in e if v != last)
    for v in verts:
        if v not in lab and deg[v] >= 2: lab[v] = fresh()
    for e in edges:
        if e in Mset: continue
        priv = [v for v in e if deg[v] == 1]
        des = rng.choice(priv)
        for v in priv:
            if v != des: lab[v] = fresh()
        lab[des] = K - sum(lab[v] for v in e if v != des)
    return lab, K
rng = random.Random(182)
stats = {}
for k in (2, 3, 4, 5):
    n = big = 0
    while n < 4000:
        g = gen(k, rng)
        if g is None: continue
        edges, M, deg = g
        lab, K = label(k, edges, M, deg, rng); n += 1
        assert all(sum(lab[v] for v in e) == K for e in edges)
        assert len(set(lab.values())) == len(lab), (k, edges, M)
        for e, f in itertools.permutations(edges, 2):
            assert not all(lab[a] <= lab[b] for a, b in zip(e, f))
        if any(abs(round(x / K)) >= 2 for x in lab.values()): big += 1
    stats[k] = (n, big)
print('hypothesis satisfied: instances, instances with a label of K-coefficient outside {-1,0,1}:', stats)
fails = tot = 0
while tot < 2000:
    g = gen(3, rng, violate=True)
    if g is None: continue
    edges, M, deg = g; lab, K = label(3, edges, M, deg, rng); tot += 1
    if len(set(lab.values())) < len(lab): fails += 1
print('negative control (last hypothesis violated, k = 3): non-injective labellings in', fails, 'of', tot)
# deterministic k = 4 instance where the proof's sentence 'alpha in {-1,0,1}' fails but the lemma holds:
# three disjoint M-edges whose 'last' vertices lie in parts 1, 2, 3, and an edge {p, l1, l2, l3} with p private.
k = 4
M = [tuple((i, m) for i in range(4)) for m in range(3)]
e = ((0, 9), (1, 0), (2, 1), (3, 2))
edges = sorted(M + [e]); deg = {}
for f in edges:
    for v in f: deg[v] = deg.get(v, 0) + 1
class Pick:
    def choice(self, seq):
        seq = list(seq)
        if seq in [list(m) for m in M]: return seq[1 + M.index(tuple(seq))]
        return seq[0]
lab, K = label(4, edges, M, deg, Pick())
assert all(sum(lab[v] for v in f) == K for f in edges) and len(set(lab.values())) == len(lab)
print('k = 4 example: label of the private vertex = %d K + lower terms; labels injective, sums constant' % round(lab[(0, 9)] / K))
