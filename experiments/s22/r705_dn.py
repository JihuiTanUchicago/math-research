# Round 705: census of tight all-pairs value-degree-2 linear supports with 4 a-values (8 cells, groups {0,1},
NC = int(__import__("sys").argv[1]); ND = NC // 2
# {2,3},{4,5},{6,7}), connected, no perfect induced matching, up to isomorphism (b, c roles kept).
# b- and c-values = partial matchings of the 8 cells (blocks of size <= 2); all dimensions are then >= 4.
import itertools, sys
from collections import Counter
import networkx as nx
import r663_claw as R
from r683_pim import twosat
from r666_lin import tight_lp
def matchings(pts):
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    for m in matchings(rest): yield m                       # a alone
    for i, b in enumerate(rest):
        for m in matchings(rest[:i] + rest[i + 1:]): yield [(a, b)] + m
grp = lambda x: x // 2
Ms = [m for m in matchings(list(range(NC))) if all(grp(a) != grp(b) for a, b in m)]
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(NC):
        if x not in lab: lab[x] = v; v += 1
    return lab
def canon(H):
    G = nx.Graph()
    for i, x in enumerate(H):
        G.add_node(('c', i), t='cell')
        for f in range(3): G.add_node((f, x[f]), t=f); G.add_edge(('c', i), (f, x[f]))
    return G
st = Counter(); buckets = {}
for mb in Ms:
    pb = set(map(frozenset, mb))
    lb = labels(mb)
    for mc in Ms:
        if pb & set(map(frozenset, mc)): continue             # linear: no pair shares two coordinates
        lc = labels(mc)
        H = [(grp(x), lb[x], lc[x]) for x in range(NC)]
        G = canon(H)
        if not nx.is_connected(G): continue
        st['connected linear'] += 1
        if twosat(H, ND): continue
        st['no PIM'] += 1
        if not tight_lp(H): continue
        st['tight'] += 1
        h = nx.weisfeiler_lehman_graph_hash(G, node_attr='t')
        L = buckets.setdefault(h, [])
        if any(nx.is_isomorphic(G, G2, node_match=lambda u, v: u['t'] == v['t']) for G2, _ in L): continue
        L.append((G, H))
reps = [H for L in buckets.values() for _, H in L]
print(dict(st)); print('d=ND connected tight all-pairs obstructions (up to isomorphism):', len(reps))
for H in reps: print(H)
