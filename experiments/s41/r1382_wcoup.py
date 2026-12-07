# Weighted coupling bound (Lemma WCOUP) on the R423 instance, sampled under the monotone coupling (X, then Y = X + K).
#   u_i(g) = g_i T_i(g_(-i)), sum_i u_i(g) = R(g) - R(0);  sum_i |phi'_i| <= total + 2 E[ sum_i (u_i(X) - u_i(Y))^+ ]  (exact inequality),
#   and the extra term vanishes for complement remainders. Also P[g(X) != g(Y)] (COUP, R424) and per-gate flip probabilities.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1382)
n=int(sys.argv[1]); M=int(sys.argv[2]); poolf=float(sys.argv[3]); k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mf=int(round(math.log(2)/p**3)); pool=allT[:max(mf,int(poolf*mf))]
fams=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in [pool[i] for i in rng.choice(len(pool),mf,replace=False)]]) for _ in range(4)]
pairs=list(itertools.combinations(range(4),2)); D=len(pairs)
bits=np.array([[(c>>d)&1 for d in range(D)] for c in range(2**D)])
tn,tw=np.polynomial.legendre.leggauss(32); tn=(tn+1)/2; tw=tw/2
Rs={"OR":lambda x: int(x.any()), "AND":lambda x: int(x.all()), "MAJ3":lambda x: int(x.sum()>=3)}
U={}
for name,R in Rs.items():
    Rv=np.array([R(bits[c]) for c in range(2**D)])
    def Rt(x): return np.prod(np.where(bits==1,x,1-x),axis=1)@Rv
    u=np.zeros((2**D,D))
    for c in range(2**D):
        g=bits[c].astype(float)
        for i in range(D):
            if g[i]==0: continue
            s=0.0
            for t,w in zip(tn,tw):
                x=t*g; x1=x.copy(); x0=x.copy(); x1[i]=1; x0[i]=0; s+=w*(Rt(x1)-Rt(x0))
            u[c,i]=s
    U[name]=(Rv,u)
joint=np.zeros((2**D,2**D)); B=5000
for _ in range(M//B):
    G=rng.random((B,len(E)))<p
    def codes(G):
        f=[(G[:,F[:,0]]&G[:,F[:,1]]&G[:,F[:,2]]).any(1) for F in fams]
        c=np.zeros(B,int)
        for d,(a,b) in enumerate(pairs): c|=((f[a]&f[b]).astype(int)<<d)
        return c
    cX=codes(G)
    for t in range(B):
        K=sorted(rng.choice(n,k,replace=False))
        for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
    cY=codes(G)
    np.add.at(joint,(cX,cY),1)
joint/=M
PX=joint.sum(1); PY=joint.sum(0)
flip=1-np.trace(joint)
pergate=[sum(joint[cx,cy] for cx in range(2**D) for cy in range(2**D) if bits[cy,d]>bits[cx,d]) for d in range(D)]
print(f"n={n} M={M} pool={poolf}: P[g(X) != g(Y)] = {flip:.4f}; per-gate flip prob = adv(g_d) = {np.round(pergate,4)} (sum {sum(pergate):.4f})")
for name,(Rv,u) in U.items():
    dP=PY-PX
    phi=u.T@dP; tot=Rv@dP
    extra=sum(joint[cx,cy]*np.clip(u[cx]-u[cy],0,None).sum() for cx in range(2**D) for cy in range(2**D) if joint[cx,cy]>0)
    print(f"  R={name:5s} total={tot:+.4f} sum|phi'|={np.abs(phi).sum():.4f} WCOUP bound total+2*extra={tot+2*extra:.4f} (extra={extra:.4f}) COUP bound 2P[flip]={2*flip:.4f}")
