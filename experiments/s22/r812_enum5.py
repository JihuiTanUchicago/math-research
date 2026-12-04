# Round 812: exhaustive classification of tight connected d-supports (two cells per group, every b- and c-value in at
# most two cells, no two cells agreeing in two coordinates) with nu_ind = target, up to isomorphism (group, value and
# leg permutations). The b-matching mb is taken up to the group symmetry (S_d on groups, swap inside each group).
import sys, itertools, time, networkx as nx
d, target = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ['x', str(d), '0', '0']
exec(open('r759_patK.py').read().split('st = Counter()')[0])
cells = list(range(n))
def matchings(pts):
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    for m in matchings(rest): yield m
    for b in rest:
        if grp(b) == grp(a): continue
        for m in matchings([x for x in rest if x != b]): yield [(a, b)] + m
M = [frozenset(frozenset(p) for p in m) for m in matchings(cells)]
print('matchings', len(M), flush=True)
syms = []
for P in itertools.permutations(range(d)):
    for sw in itertools.product(range(2), repeat=d):
        syms.append([2 * P[grp(x)] + ((x % 2) ^ sw[grp(x)]) for x in cells])
def canon_m(m):
    return min(tuple(sorted(tuple(sorted((s[a], s[b]))) for a, b in map(tuple, m))) for s in syms)
reps = {}
for m in M: reps.setdefault(canon_m(m), m)
print('mb orbit reps', len(reps), flush=True)
def graph(H, lp=(0, 1, 2)):
    G = nx.Graph()
    for k, x in enumerate(H):
        G.add_node(('cell', k), t='cell')
        for leg in range(3):
            v = ('v', leg, x[leg]); G.add_node(v, t='val'); G.add_edge(('cell', k), v, leg=lp[leg])
    return G
nm = lambda a, b: a['t'] == b['t']; em = lambda a, b: a['leg'] == b['leg']
def inv(H):
    return min(nx.weisfeiler_lehman_graph_hash(graph(H, lp), node_attr='t', edge_attr='leg') for lp in itertools.permutations(range(3)))
types = []; cnt = 0; t0 = time.time()
for i, mb in enumerate(reps.values()):
    lb = labels([tuple(p) for p in mb])
    for mc in M:
        if mb & mc: continue
        lc = labels([tuple(p) for p in mc]); H = [(grp(x), lb[x], lc[x]) for x in cells]
        if not connected(H) or nu_ind(H) != target or not tight_lp(H): continue
        cnt += 1; h = inv(H)
        for t in types:
            if t[0] == h and any(nx.is_isomorphic(graph(H, lp), t[1], node_match=nm, edge_match=em) for lp in itertools.permutations(range(3))):
                t[3] += 1; break
        else:
            types.append([h, graph(H), H, 1]); print('NEW TYPE', len(types), H, 'values', len(set(x[1] for x in H)), len(set(x[2] for x in H)), flush=True)
    print('progress mb', i + 1, '/', len(reps), 'candidates', cnt, 'types', len(types), round(time.time() - t0), flush=True)
print('DONE candidates', cnt, 'types', len(types), [(k + 1, t[3]) for k, t in enumerate(types)], flush=True)
