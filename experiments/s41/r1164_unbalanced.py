# Round 1163: CLIQUE-native analogue of the hyperplane witness.
# N: X = p-thinning of the complete (k-1)-partite graph on a uniformly random equipartition pi (p uniform in [p0, p1]).
# P: Y = X + e, e uniform among intra-part pairs. f = CLIQUE_k: f(X) = 0 always; estimate Pr[f(Y) = 1].
import random, itertools
random.seed(1164); ALPHA=0.5
def has_transversal_clique(adj, cand, need):
    # is there a clique of size `need` inside cand (cand already common neighbours of the added edge)?
    cand=list(cand)
    def ext(R,P):
        if len(R)==need: return True
        for i,v in enumerate(P):
            if len(R)+len(P)-i<need: return False
            if ext(R+[v],[w for w in P[i+1:] if w in adj[v]]): return True
        return False
    return ext([],cand)
out=[]
for m,k,p0,p1,T in [(60,4,0.5,0.75,200),(90,5,0.6,0.85,200),(120,6,0.7,0.9,120),(160,7,0.75,0.9,80)]:
    hit=0
    for t in range(T):
        perm=list(range(m)); random.shuffle(perm); big=int(ALPHA*m); col={v:(0 if i<big else 1+(i-big)%(k-2)) for i,v in enumerate(perm)}
        p=random.uniform(p0,p1)
        adj={v:set() for v in range(m)}
        for a,b in itertools.combinations(range(m),2):
            if col[a]!=col[b] and random.random()<p: adj[a].add(b); adj[b].add(a)
        while True:
            u,v=random.sample(range(m),2)
            if col[u]==col[v]==0: break
        common=adj[u]&adj[v]
        hit+=has_transversal_clique(adj,common,k-2)
    out.append(f"giant part alpha={ALPHA}, intra pairs inside the giant part fraction ~{ALPHA**2:.2f}: m={m} k={k} p in [{p0},{p1}]: Pr[CLIQUE_k(X+e)=1] ~ {hit}/{T}; CLIQUE_k(X)=0 always ((k-1)-partite)")
    print(out[-1],flush=True)
open('r1164_out.txt','w').write("\n".join(out)+"\n")
