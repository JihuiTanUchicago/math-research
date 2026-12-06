# Round 1173: sprinkling dominance for clique-count tests on the giant-part witness (Theorem CC).
# N = number of triangles (r = 1) or K4 (r = 2). Delta_e = cliques created by the giant-internal pair e.
# Sprinkle each absent host pair with probability q = K * E[Delta_e] / ((1-p) |H| avg_H Delta); check
# Pr[N(Z) - N(X) >= Delta_e] (needed to dominate Y = X + e).
import numpy as np, itertools
rng=np.random.default_rng(1173)
def trial(m,k,alpha,p,r,K):
    perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
    lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
    inter=lab[:,None]!=lab[None,:]
    A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T
    def created(Amat,a,b):
        N=np.nonzero(Amat[a]&Amat[b])[0]
        if r==1: return len(N)
        sub=Amat[np.ix_(N,N)]; return int(sub.sum()//2)
    G=[(a,b) for a in range(m) for b in range(a+1,m) if lab[a]==lab[b]==0]
    a,b=G[rng.integers(len(G))]; de=created(A,a,b)
    Hn=[(c,d) for c in range(m) for d in range(c+1,m) if inter[c,d] and not A[c,d]]
    smp=[Hn[i] for i in rng.integers(0,len(Hn),200)]
    avgH=np.mean([created(A,c,d) for c,d in smp])
    Gs=[G[i] for i in rng.integers(0,len(G),200)]; avgG=np.mean([created(A,c,d) for c,d in Gs])
    q=min(1.0,K*avgG/(len(Hn)*avgH))
    S=[Hn[i] for i in np.nonzero(rng.random(len(Hn))<q)[0]]
    # lower bound N(Z) - N(X) >= sum over sprinkled j of Delta_j(X)
    gain=sum(created(A,c,d) for c,d in S)
    return de,avgG,avgH,q,gain
out=[]
for m,k,r in [(60,6,1),(60,6,2),(100,6,1),(100,6,2)]:
    res=[trial(m,k,0.5,0.6,r,8) for _ in range(40)]
    succ=np.mean([g>=d for d,_,_,_,g in res]); ratio=np.mean([aG/aH for _,aG,aH,_,_ in res]); qs=np.mean([q for *_,q,_ in res])
    out.append(f"m={m} k={k} r={r}: avg_G Delta / avg_H Delta = {ratio:.2f}; q (K=8) = {qs:.5f} (q*n = {qs*m*(m-1)/2:.1f}); Pr[sprinkle gain >= Delta_e] = {succ:.3f}")
    print(out[-1],flush=True)
open('r1173_out.txt','w').write("\n".join(out)+"\n")
