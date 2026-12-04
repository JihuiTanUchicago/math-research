# Round 812: match the exhaustively enumerated d = 5 types (r812_enum5.txt) with the sampled types (r807_types.txt).
import itertools, ast, re, networkx as nx
def graph(H, lp=(0, 1, 2)):
    G = nx.Graph()
    for k, x in enumerate(H):
        G.add_node(('cell', k), t='cell')
        for leg in range(3):
            v = ('v', leg, x[leg]); G.add_node(v, t='val'); G.add_edge(('cell', k), v, leg=lp[leg])
    return G
nm = lambda a, b: a['t'] == b['t']; em = lambda a, b: a['leg'] == b['leg']
E = [ast.literal_eval(re.search(r'(\[.*\])', l).group(1)) for l in open('r812_enum5.txt') if l.startswith('NEW TYPE')]
S = [ast.literal_eval(l) for l in open('r807_types.txt') if l.strip()]
for i, H in enumerate(E, 1):
    m = [j for j, K in enumerate(S, 1) if any(nx.is_isomorphic(graph(H, lp), graph(K), node_match=nm, edge_match=em) for lp in itertools.permutations(range(3)))]
    print('enumerated', i, '-> sampled', m)
