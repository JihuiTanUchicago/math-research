# Bound: Q(T_G) <= min over part pairs (f,g) and A subset E_fg of nu(A) + tau(E \ A)  (R118 k=2 + Q(S+R) <= Q(S)+sr(R)); compare with nu and min_f m_f
import random, itertools, networkx as nx
exec(open('r606_mixed.py').read().split('rng=random.Random(1)')[0])
def tau(E,V):
    for k in range(len(V)+1):
        for C in itertools.combinations(V,k):
            if all(u in C or v in C for u,v in E): return k
def nuE(E):
    G=nx.Graph(); G.add_edges_from(E); return len(nx.max_weight_matching(G,maxcardinality=True))
rng=random.Random(1); stats={'=nu':0,'>nu':0}; improved=0
for t in range(120):
    n_per=rng.randint(2,4); parts,E=graph(n_per,3,rng.randrange(10**6))
    if not E: continue
    pid={v:i for i,p in enumerate(parts) for v in p}; V=sorted({x for e in E for x in e})
    best=10**9
    for f,g in [(0,1),(0,2),(1,2)]:
        Efg=[e for e in E if {pid[e[0]],pid[e[1]]}=={f,g}]
        for r in range(len(Efg)+1):
            for A in itertools.combinations(Efg,r):
                rest=[e for e in E if e not in A]
                best=min(best,(nuE(list(A)) if A else 0)+tau(rest,V))
    v=nu(E); m=min(mf(support(parts,E),f) for f in range(3))
    if best==v: stats['=nu']+=1
    else: stats['>nu']+=1
    improved+= best<m
print(stats, "bound strictly below min_f m_f in", improved, "graphs")
