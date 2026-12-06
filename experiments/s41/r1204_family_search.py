# Round 1204: first search for a growing VTW family (C1202): random symmetric connection sets S of circulants C_n(S),
# n = 23..41, keeping K_k-saturated ones (k = clique number + 1) with codegree margin >= 0 and rooted-triangle margin >= 0
# (as in r1202). Reports, per n, the number found and the largest k among them. Time-limited.
import itertools, networkx as nx, numpy as np, time
rng=np.random.default_rng(1204); t0=time.time(); out=[]
def check(n,S0):
    G=nx.circulant_graph(n,S0); S=set(G[0])
    w=max(len(c) for c in nx.find_cliques(G)); k=w+1
    if w<3: return None
    N0=S; non=[j for j in range(1,n) if j not in S]
    if not non: return None
    def cod(j): return len(N0&set(G[j]))
    def tri(j):
        C=N0&set(G[j]); return sum(1 for a,b in itertools.combinations(C,2) if G.has_edge(a,b))
    for j in non:
        C=list(N0&set(G[j]))
        if not C or max((len(c) for c in nx.find_cliques(G.subgraph(C))),default=0)<k-2: return None
    mc=max(cod(i) for i in S); mt=max(tri(i) for i in S)
    m1=min(mc-cod(j) for j in non); m2=min(mt-tri(j) for j in non)
    return k,m1,m2
for n in range(23,42,2):
    half=list(range(1,n//2+1)); found=[]; tries=0
    while tries<400 and time.time()-t0<500:
        tries+=1; r=int(rng.integers(len(half)//3,2*len(half)//3+1)); S0=sorted(rng.choice(half,r,replace=False).tolist())
        res=check(n,S0)
        if res and res[1]>=0 and res[2]>=0: found.append((res[0],S0,res[1],res[2]))
    ks=sorted({f[0] for f in found})
    best=max(found,key=lambda f:f[0]) if found else None
    out.append(f"n={n}: tries {tries}, found {len(found)} (k values {ks}); largest k example: {best}")
    print(out[-1],flush=True)
    if time.time()-t0>500: break
open('experiments/s41/r1204_out.txt','w').write("\n".join(out)+"\n")
