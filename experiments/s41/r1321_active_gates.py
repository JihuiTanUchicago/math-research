# Number of simultaneously active inner gates for a majority of subset-edge-count majorities:
# inner gate i = [|E(S_i) cap X| >= theta_i], S_i a random half of the vertices, theta_i = median; outer = threshold over i.
# Inner gate i is active at (W, K) iff 0 < theta_i - |E(S_i) cap W| <= (number of absent pairs of E(K cap S_i)).
import numpy as np, sys
rng=np.random.default_rng(1321)
for n,m in [(60,60),(60,600),(120,120),(120,1200),(240,240)]:
    kappa=np.log(n)
    S=(rng.random((m,n))<0.5)
    # median thresholds by pilot
    pil=[]
    for t in range(60):
        A=np.triu(rng.random((n,n))<0.5,1)
        pil.append([A[np.ix_(s,s)].sum() for s in S])
    theta=np.median(np.array(pil),axis=0)+1
    act=[]
    for t in range(300):
        A=np.triu(rng.random((n,n))<0.5,1); Afull=A|A.T
        K=np.nonzero(rng.random(n)<kappa/n)[0]
        cnt=np.array([A[np.ix_(s,s)].sum() for s in S])
        reach=[]
        for s in S:
            Ks=K[s[K]]
            if len(Ks)<2: reach.append(0); continue
            sub=Afull[np.ix_(Ks,Ks)]; reach.append(int((~sub).sum()-len(Ks))//2)
        d=theta-cnt; reach=np.array(reach)
        act.append(int(((d>0)&(d<=reach)).sum()))
    act=np.array(act)
    print(f"n={n} gates m={m}: mean active={act.mean():.3f}, Pr[>=1]={np.mean(act>=1):.3f}, Pr[>=2]={np.mean(act>=2):.3f}, max={act.max()}")
