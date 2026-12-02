# Order-3 candidate: T = sum_e x_a (x) y_b (x) (z_c + w_e)  for 3-partite H; compare Q_F2 with nu(H) (3DM) and bipartite nu of projection
import itertools, random, time, networkx as nx
exec(open('r572_subrank.py').read().split('tests = {')[0])
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
def nuproj(H):
    G=nx.Graph(); G.add_edges_from({(('a',e[0]),('b',e[1])) for e in H}); return len(nx.max_weight_matching(G,maxcardinality=True))
rng=random.Random(8); n=3; res=[]
for t in range(40):
    H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(3,7))})
    v=nu3(H); p=nuproj(H)
    if v==p: continue
    cells=[(a,b,c) for a,b,c in H]+[(a,b,n+j) for j,(a,b,c) in enumerate(H)]
    dims=[n,n,n+len(H)]; q=0
    for r in range(1,p+1):
        if subrank_ge(dims,cells,r): q=r
        else: break
    print(f"H={H} nu3={v} nu_proj={p} Q_F2={q}",flush=True); res.append((v,p,q))
print("cases",len(res),"Q==nu3:",sum(1 for v,p,q in res if q==v),"Q==nu_proj:",sum(1 for v,p,q in res if q==p))
