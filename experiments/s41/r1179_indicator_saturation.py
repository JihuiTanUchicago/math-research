# Round 1179: Razborov clique indicators saturate on the CLIQUE witness: X contains K_l for every l <= k - 1,
# with many copies, so approximators built from clique indicators of size <= l are identically 1 on X and Y.
import numpy as np, itertools
rng=np.random.default_rng(1179)
def count_cliques(A,l):
    m=len(A); cnt=0
    def ext(R,P,depth):
        nonlocal cnt
        if depth==l: cnt+=1; return
        for i,v in enumerate(P):
            ext(R+[v],[w for w in P[i+1:] if A[v,w]],depth+1)
    ext([],list(range(m)),0); return cnt
out=[]
for m,k,alpha,p in [(40,5,0.5,0.6),(60,6,0.5,0.6),(60,6,0.5,0.5)]:
    res={l:[] for l in range(2,k)}
    for t in range(5):
        perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
        lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
        inter=lab[:,None]!=lab[None,:]
        A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T
        for l in range(2,k): res[l].append(count_cliques(A,l))
    out.append(f"m={m} k={k} alpha={alpha} p={p}: mean number of K_l in X: "+", ".join(f"l={l}: {np.mean(v):.0f} (min {min(v)})" for l,v in res.items())+f"; K_{k} count is 0 by construction")
    print(out[-1],flush=True)
open('r1179_out.txt','w').write("\n".join(out)+"\n")
