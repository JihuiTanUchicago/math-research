# order 3: min_f m_f(T_G) vs nu(G) for R100 graph tensors (3-coloured graphs, private index in third part)
import random, networkx as nx
exec(open('r580_asym.py').read().split('# sanity')[0])
def mf(T,f):
    others=[i for i in range(3) if i!=f]; B=nx.Graph()
    for s in T: B.add_edge(('L',s[others[0]]),('R',s[others[1]]))
    return len(nx.max_weight_matching(B,maxcardinality=True))
rng=random.Random(1); stats={'eq':0,'gt':0}; ex=None
for t in range(300):
    n_per=rng.randint(2,6); parts,E=graph(n_per,3,rng.randrange(10**6))
    if not E: continue
    T=support(parts,E); m=min(mf(T,f) for f in range(3)); v=nu(E)
    if m==v: stats['eq']+=1
    else:
        stats['gt']+=1
        if ex is None or len(E)<len(ex[1]): ex=(parts,E,m,v)
print(stats); print("smallest gap example:",ex)
