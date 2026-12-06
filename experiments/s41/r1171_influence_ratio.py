# Round 1171: Lemma COMP check. For the giant-part witness at fixed (pi, p), compare the directional influence of
# outside directions i in G_pi (giant-internal pairs) with host directions j in H_pi \ X, for local-statistic tests
# g = [N_theta(x) >= c], N_theta = #edges with codegree >= theta. Inf_i = P(g(X + i) = 1, g(X) = 0).
# Reports avg_G Inf / avg_H Inf (ratio C of Lemma COMP).
import numpy as np
rng=np.random.default_rng(1171)
def setup(m,k,alpha):
    perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
    lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
    return lab
def N_and_delta(A,cod,theta,a,b):
    # count of edges with codeg >= theta, and the change when pair ab is added
    iu=np.triu(A,1); base=int(((cod>=theta)&iu).sum())
    # after adding ab: codeg(a,w) += 1 for w ~ b; codeg(b,w) += 1 for w ~ a; new edge ab with codeg cod[a,b]
    d=0
    for x,y in ((a,b),(b,a)):
        ws=np.nonzero(A[y])[0]; ws=ws[ws!=x]
        # edges (x,w) present with codeg exactly theta-1 become >= theta
        d+=int(((cod[x,ws]==theta-1)&A[x,ws]).sum())
    # pairs (a,w) and (b,w) both incremented when w ~ a and w ~ b? codeg(a,w) gets +1 only through b; fine
    d+=int(cod[a,b]>=theta)
    return base,d
out=[]
for m,k,alpha,p in [(80,6,0.5,0.6),(120,6,0.5,0.6),(120,6,0.6,0.6),(200,6,0.5,0.6),(300,6,0.5,0.6)]:
    lab=setup(m,k,alpha); inter=lab[:,None]!=lab[None,:]
    G=[(a,b) for a in range(m) for b in range(a+1,m) if lab[a]==lab[b]==0]
    T=600; recs=[]
    for t in range(T):
        A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T
        Ai=A.astype(np.int32); cod=Ai@Ai
        theta=int(np.median(cod[np.triu(A,1)]))+2
        a,b=G[rng.integers(len(G))]
        while True:
            c,d=rng.integers(0,m,2)
            if c!=d and inter[c,d] and not A[c,d]: break
        nb,dG=N_and_delta(A,cod,theta,a,b); _,dH=N_and_delta(A,cod,theta,c,d)
        recs.append((nb,dG,dH))
    nb=np.array([r[0] for r in recs]); dG=np.array([r[1] for r in recs]); dH=np.array([r[2] for r in recs])
    # influence for threshold c: P(nb < c <= nb + delta); average over c in the central range
    cs=np.arange(int(np.quantile(nb,0.2)),int(np.quantile(nb,0.8))+1)
    infG=np.mean([np.mean((nb<c)&(nb+dG>=c)) for c in cs]); infH=np.mean([np.mean((nb<c)&(nb+dH>=c)) for c in cs])
    out.append(f"m={m} k={k} alpha={alpha} p={p}: mean count change G-direction {dG.mean():.2f}, H-direction {dH.mean():.2f}; avg influence G {infG:.4f}, H {infH:.4f}, ratio {infG/max(infH,1e-12):.2f}")
    print(out[-1],flush=True)
open('r1171_out.txt','w').write("\n".join(out)+"\n")
