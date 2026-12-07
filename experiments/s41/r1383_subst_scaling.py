# Substitution loss of WCOUP for an OR remainder over D distinct spread triangle-OR gates (P_X[gate] = q), n = 60, k = 6,
# threshold density, families drawn from a common pool (pool = 3 x D x family size). Under the monotone coupling:
#   u_i = g_i / N (R417), loss = E[ 1{N_X >= 1} (1 - N_X/N_Y) ],  phi_i = E[g_i(Y)/N_Y - g_i(X)/N_X],  total = P[N_Y>=1] - P[N_X>=1].
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1383)
n=60; k=6; p=n**(-2/(k-1)); q=float(sys.argv[2]) if len(sys.argv)>2 else 0.2; M=int(sys.argv[1])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mf=max(1,int(round(math.log(1/(1-q))/p**3)))
print(f"n={n} k={k} p={p:.4f} q={q} family size {mf}, M={M} coupled samples")
for D in (2,4,8,16):
    pool=allT[:3*D*mf]
    fams=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in [pool[i] for i in rng.choice(len(pool),mf,replace=False)]]) for _ in range(D)]
    B=5000; S=dict(totX=0,totY=0,loss=0.0,flip=0,single=np.zeros(D)); phiacc=np.zeros(D)
    for _ in range(M//B):
        G=rng.random((B,len(E)))<p
        gX=np.array([(G[:,F[:,0]]&G[:,F[:,1]]&G[:,F[:,2]]).any(1) for F in fams]).astype(float)
        for t in range(B):
            K=sorted(rng.choice(n,k,replace=False))
            for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
        gY=np.array([(G[:,F[:,0]]&G[:,F[:,1]]&G[:,F[:,2]]).any(1) for F in fams]).astype(float)
        NX=gX.sum(0); NY=gY.sum(0)
        S["totX"]+=int((NX>0).sum()); S["totY"]+=int((NY>0).sum())
        S["loss"]+=float(np.where(NX>0,1-NX/np.maximum(NY,1),0).sum())
        S["flip"]+=int((gX!=gY).any(0).sum()); S["single"]+=(gY-gX).sum(1)
        phiacc+=(np.where(NY>0,gY/np.maximum(NY,1),0)-np.where(NX>0,gX/np.maximum(NX,1),0)).sum(1)
    tot=(S["totY"]-S["totX"])/M; loss=S["loss"]/M; adv1=S["single"]/M; phi=phiacc/M
    print(f"  D={D:2d}: total={tot:.4f} sum|phi|={np.abs(phi).sum():.4f} (neg {int((phi<0).sum())}) loss={loss:.4f} WCOUP={tot+2*loss:.4f} "
          f"union sum adv={adv1.sum():.4f} P[any flip]={S['flip']/M:.4f} mean adv={adv1.mean():.4f} P_X[OR]={S['totX']/M:.3f}")
