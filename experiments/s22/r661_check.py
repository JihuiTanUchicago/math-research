# R143 check: random cell graphs of max degree 2 (random proper colourings), F2: Q = alpha.
import random, itertools, networkx as nx
exec(open('r572_subrank.py').read().split('tests = {')[0])
rng=random.Random(661); ok=tot=0
for t in range(40):
    n=rng.randint(3,8); G=nx.Graph(); G.add_nodes_from(range(n)); cols={}
    for _ in range(3*n):
        u,v=rng.sample(range(n),2)
        if G.has_edge(u,v) or G.degree(u)>=2 or G.degree(v)>=2: continue
        used={cols[e] for e in cols if u in e or v in e}
        free=[c for c in range(3) if c not in used]
        if not free: continue
        c=rng.choice(free); G.add_edge(u,v); cols[(u,v)]=c
    cells=[]
    for x in range(n):
        c=[('p',x,f) for f in range(3)]
        for (u,v),col in cols.items():
            if x in (u,v): c[col]=('e',u,v)
        cells.append(tuple(c))
    maps=[{v:i for i,v in enumerate(sorted({c[f] for c in cells},key=str))} for f in range(3)]
    H=[tuple(maps[f][c[f]] for f in range(3)) for c in cells]; d=[len(m) for m in maps]
    a=len(nx.maximal_independent_set(G)) if False else max(len(s) for s in [nx.algorithms.approximation.maximum_independent_set(G)])
    # exact alpha by brute force
    a=max(k for k in range(n+1) for S in itertools.combinations(range(n),k) if all(not G.has_edge(x,y) for x,y in itertools.combinations(S,2)))
    good=subrank_ge(d,H,a) and not subrank_ge(d,H,a+1)
    tot+=1; ok+=good
print(f"R143 F2 check: Q = alpha in {ok}/{tot}")
