# Round 678: strengthened Lemma F. For every full restriction (B, C) (F2 SAT solution), is there an induced
# matching S (one cell per a-group) and a permutation sigma with b_x(sigma p) c_x(sigma p) != 0 for x = S_p?
import sys, random, itertools, time
from collections import Counter
import networkx as nx
import r663_claw as R
from r676_model import Q_format_model
from r666_lin import tight_lp
def induced(S, H):
    for f in range(3):
        if len({x[f] for x in S}) < len(S): return False
    vals = [{x[f] for x in S} for f in range(3)]
    return not any(y not in S and all(y[f] in vals[f] for f in range(3)) for y in H)
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); bad = []
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(4, min(13, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, d = R.relabel(H)
        if not tight_lp(H): continue
        out = Q_format_model(H)
        if out is None: continue
        Hp, Bm, Cm = out; r = len(Bm)
        groups = [[x for x in Hp if x[0] == p] for p in range(r)]
        cov = {x: {i for i in range(r) if Bm[i][x[1]] and Cm[i][x[2]]} for x in Hp}
        found = False
        for S in itertools.product(*groups):
            if not induced(list(S), Hp): continue
            G = nx.Graph(); G.add_nodes_from([('p', p) for p in range(r)] + [('i', i) for i in range(r)])
            G.add_edges_from((('p', p), ('i', i)) for p, x in enumerate(S) for i in cov[x])
            if len(nx.bipartite.maximum_matching(G, top_nodes=[('p', p) for p in range(r)])) // 2 == r: found = True; break
        st[('strong F holds', found)] += 1
        if not found and len(bad) < 3: bad.append((Hp, Bm, Cm)); print('FAIL', Hp, Bm, Cm, flush=True)
    print('STATS', dict(st))
