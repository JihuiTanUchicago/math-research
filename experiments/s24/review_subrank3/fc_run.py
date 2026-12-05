import networkx as nx, itertools, sys
from networkx.generators.atlas import graph_atlas_g
src=open('/home/claude/math-research/experiments/s24/r963_gfp.py').read().split("if __name__ == '__main__':")[0]
exec(src)
def fc(G):
    for v in G:
        H=G.copy(); H.remove_node(v)
        if 2*len(nx.max_weight_matching(H,maxcardinality=True))!=H.number_of_nodes(): return False
    return True
res=[]
for G in graph_atlas_g():
    if G.number_of_nodes() not in (3,5) or not nx.is_connected(G) or not fc(G): continue
    n=list(G); seen=set(); cols=[]
    for c in itertools.product((1,2,3),repeat=len(n)):
        d=dict(zip(n,c))
        if not all(d[u]!=d[v] for u,v in G.edges()): continue
        # canonical up to colour permutation
        key=min(tuple(pi[x-1] for x in c) for pi in itertools.permutations((1,2,3)))
        if key in seen: continue
        seen.add(key); cols.append(d)
    if not cols: continue
    nu=len(nx.max_weight_matching(G,maxcardinality=True))
    for d in cols:
        ok,t,_=solve(3,nu+1,d,list(G.edges()),float(sys.argv[1]))
        print(G.number_of_nodes(),G.number_of_edges(),sorted(G.edges()),d,'nu',nu,'Q>=nu+1 over F3:',ok,round(t,1),flush=True)
