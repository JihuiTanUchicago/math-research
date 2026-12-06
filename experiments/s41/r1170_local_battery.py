# Round 1170: battery of monotone local statistics on the giant-part CLIQUE witness (coupled X, Y = X + e).
# Per-edge statistics: codegree c(uv); K4 count through uv (edges inside the common neighbourhood); triangle-weighted
# codegree sum_w in N(u) cap N(v) deg(w). Tests: max over edges >= theta, and count of edges with stat >= theta.
# Density mixture p ~ U[p0, p1]; theta fitted on half the samples, advantage reported on the other half.
import numpy as np
rng=np.random.default_rng(1170)
def make(m,k,alpha,p):
    perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
    lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
    A=np.triu((rng.random((m,m))<p)&(lab[:,None]!=lab[None,:]),1); A=A|A.T
    g=np.where(lab==0)[0]; u,v=rng.choice(g,2,replace=False)
    B=A.copy(); B[u,v]=B[v,u]=True
    return A,B
def stats(A):
    Ai=A.astype(np.int64); cod=Ai@Ai; deg=Ai.sum(1)
    iu,jv=np.nonzero(np.triu(A,1))
    c=cod[iu,jv]
    k4=np.empty(len(iu),np.int64); wd=np.empty(len(iu),np.int64)
    for t,(a,b) in enumerate(zip(iu,jv)):
        N=A[a]&A[b]; idx=np.nonzero(N)[0]
        k4[t]=A[np.ix_(idx,idx)].sum()//2
        wd[t]=deg[idx].sum()
    return {"codeg":c,"K4":k4,"wdeg":wd}
out=[]
for m,k,alpha in [(120,6,0.5),(120,6,0.6)]:
    T=160; recs=[]
    for t in range(T):
        p=rng.uniform(0.5,0.7); A,B=make(m,k,alpha,p)
        sa,sb=stats(A),stats(B); recs.append((sa,sb))
    half=T//2
    for name in ("codeg","K4","wdeg"):
        mx=np.array([r[0][name].max() for r in recs]); my=np.array([r[1][name].max() for r in recs])
        th=max(range(int(mx.min()),int(my.max())+2),key=lambda h: np.mean(my[:half]>=h)-np.mean(mx[:half]>=h))
        advmax=np.mean(my[half:]>=th)-np.mean(mx[half:]>=th)
        # count test: number of edges with stat >= q-quantile threshold; fit threshold level and count cut
        lv=np.quantile(np.concatenate([r[0][name] for r in recs[:20]]),[0.5,0.9,0.99])
        best=0.0
        for L in lv:
            cx=np.array([(r[0][name]>=L).sum() for r in recs]); cy=np.array([(r[1][name]>=L).sum() for r in recs])
            c=max(range(int(cx.min()),int(cy.max())+2),key=lambda h: np.mean(cy[:half]>=h)-np.mean(cx[:half]>=h))
            best=max(best,np.mean(cy[half:]>=c)-np.mean(cx[half:]>=c))
        out.append(f"m={m} k={k} alpha={alpha} stat={name}: max-test held-out advantage {advmax:.3f}; best count-test held-out advantage {best:.3f}")
        print(out[-1],flush=True)
open('r1170_out.txt','w').write("\n".join(out)+"\n")
