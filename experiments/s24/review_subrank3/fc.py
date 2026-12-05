import networkx as nx, itertools
from networkx.generators.atlas import graph_atlas_g
def fc(G):
    for v in G:
        H=G.copy(); H.remove_node(v)
        if 2*len(nx.max_weight_matching(H,maxcardinality=True))!=H.number_of_nodes(): return False
    return True
def col3(G):
    n=list(G)
    for c in itertools.product(range(3),repeat=len(n)):
        d=dict(zip(n,c))
        if all(d[u]!=d[v] for u,v in G.edges()): return True
    return False
out=[]
for G in graph_atlas_g():
    if G.number_of_nodes() in (3,5) and nx.is_connected(G) and fc(G) and col3(G):
        out.append((G.number_of_nodes(),G.number_of_edges()))
print(len(out),sorted(out))
