# Round 1169: codegree attack on the balanced CLIQUE witness CW at FIXED density vs density mixture.
# g_theta(x) = [exists edge uv of x with codeg_x(u, v) >= theta]  (monotone, polynomial size).
# Coupled samples (X, Y = X + e). Report P(g(Y)) - P(g(X)) for the best theta (fit on half, evaluate on other half).
import numpy as np
rng=np.random.default_rng(1169)
def sample(m,k,p):
    perm=rng.permutation(m); lab=np.empty(m,int); big=m//2
    lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
    inter=lab[:,None]!=lab[None,:]
    A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T
    while True:
        u,v=rng.integers(0,m,2)
        if u!=v and lab[u]==lab[v]==0: break
    Ai=A.astype(np.int32); cod=Ai@Ai
    mx=int((cod*A).max())                       # max codegree over edges of X
    # Y = X + uv: codegrees of other edges change only for edges at u or v; recompute exactly
    B=A.copy(); B[u,v]=B[v,u]=True; Bi=B.astype(np.int32); codB=Bi@Bi
    my=int((codB*B).max())
    return mx,my
out=[]
for m,k in [(200,5),(400,5),(400,8)]:
    for mode,(p0,p1) in [("fixed p=0.6",(0.6,0.6)),("p uniform [0.5,0.7]",(0.5,0.7))]:
        T=300
        S=[sample(m,k,rng.uniform(p0,p1)) for _ in range(T)]
        mx=np.array([a for a,b in S]); my=np.array([b for a,b in S])
        half=T//2
        best=max(range(int(mx.min()),int(my.max())+2), key=lambda th: np.mean(my[:half]>=th)-np.mean(mx[:half]>=th))
        adv=np.mean(my[half:]>=best)-np.mean(mx[half:]>=best)
        out.append(f"GIANT alpha=1/2: m={m} k={k} {mode}: best theta={best}, held-out advantage P(g(Y))-P(g(X)) = {adv:.3f}")
        print(out[-1],flush=True)
open('r1169_giant_out.txt','w').write("\n".join(out)+"\n")
