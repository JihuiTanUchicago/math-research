# Round 806: sample tight connected d-supports (two cells per a-value, values in <= 2 cells) with nu_ind = target and
# classify them up to isomorphism (value permutations and leg permutations) with networkx (WL hash + VF2).
import sys, itertools, networkx as nx
d, seed, want, target = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sys.argv = ['x', str(d), str(seed), '0']
exec(open('r759_patK.py').read().split('st = Counter()')[0])
def graph(H, lp=(0, 1, 2)):
    G = nx.Graph()
    for k, x in enumerate(H):
        G.add_node(('cell', k), t='cell')
        for leg in range(3):
            v = ('v', leg, x[leg]); G.add_node(v, t='val')
            G.add_edge(('cell', k), v, leg=lp[leg])
    return G
nm = lambda a, b: a['t'] == b['t']; em = lambda a, b: a['leg'] == b['leg']
types = []   # (hash, graph, example, count)
seen = set(); tried = 0
while sum(t[3] for t in types) < want:
    mb, mc = rand_matching(0.8), rand_matching(0.8)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H)); tried += 1
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != target: continue
    G0 = graph(H)
    for t in types:
        if any(nx.is_isomorphic(graph(H, lp), t[1], node_match=nm, edge_match=em) for lp in itertools.permutations(range(3))):
            t[3] += 1; break
    else:
        types.append([None, G0, H, 1]); print('NEW TYPE', len(types), H, 'values', len(set(x[1] for x in H)), len(set(x[2] for x in H)), flush=True)
    if len(seen) % 200 == 0: print('progress supports', sum(t[3] for t in types), 'types', len(types), flush=True)
print('DONE', [(i + 1, t[3]) for i, t in enumerate(types)], flush=True)
