# Round 825: test of mixed Lemma F over F_2: random supports with every value in at most two cells, no two cells
# agreeing in two coordinates; s(Z) = slice cover number = n - (maximum matching of the cell graph, private values
# counted as loops via Gallai: s = n - mu). Whenever Q_F2(T_Z) = s(Z), check nu_ind(Z) = s(Z). Report cases where the
# minimum covers necessarily use several legs.
import random, sys, time, itertools
import networkx as nx
exec(open('r572_subrank.py').read().split('tests = {')[0])
from r814_ess import nu_ind
def Q_ge(H, r):
    vals = [sorted({h[f] for h in H}) for f in range(3)]
    mp = [{v: i for i, v in enumerate(vs)} for vs in vals]
    return subrank_ge([len(v) for v in vals], [tuple(mp[f][h[f]] for f in range(3)) for h in H], r)
def cover(H):
    G = nx.Graph(); G.add_nodes_from(range(len(H)))
    for i, j in itertools.combinations(range(len(H)), 2):
        if any(H[i][f] == H[j][f] for f in range(3)): G.add_edge(i, j)
    return len(H) - len(nx.max_weight_matching(G, maxcardinality=True)), G
rng = random.Random(int(sys.argv[1])); t0 = time.time(); tot = hit = mixed = bad = 0
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(4, 9); nv = rng.randint(3, 6); H = []; cnt = {}
    for _ in range(80):
        c = tuple(rng.randrange(nv) for _ in range(3))
        if any(cnt.get((f, c[f]), 0) >= 2 for f in range(3)) or any(sum(c[f] == d[f] for f in range(3)) >= 2 for d in H): continue
        H.append(c)
        for f in range(3): cnt[(f, c[f])] = cnt.get((f, c[f]), 0) + 1
        if len(H) == n: break
    s, G = cover(H); tot += 1
    if not Q_ge(H, s): continue
    hit += 1
    legs = {f for i, j in G.edges() for f in range(3) if H[i][f] == H[j][f]}
    mixed += len(legs) >= 2
    if nu_ind(H) != s: bad += 1; print('COUNTEREXAMPLE', H, 's', s, 'nu', nu_ind(H), flush=True)
print('tested', tot, 'with Q = s', hit, '(shared values in >= 2 legs:', mixed, ') failures', bad, flush=True)
