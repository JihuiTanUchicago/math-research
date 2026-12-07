# C1323' on correlated distinct gates. n, k = 6, threshold density. Four triangle-OR families f_1..f_4 drawn from a common pool
# (overlap controlled by pool size); six distinct AND gates g = f_a AND f_b over all pairs (approximators 0), correlated through
# shared triangles/edges and the planted clique. Joint law of the 6-bit gate vector under X and Y by Monte Carlo; quotient-game
# Shapley charges exact from the joint law; compared with the independent-gate prediction (R418 product formula with measured
# marginals). Remainders: OR, AND, MAJ (>= 3 of 6), and depth-3 OR of three ANDs of gate pairs.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1381)
n=int(sys.argv[1]); M=int(sys.argv[2]); poolf=float(sys.argv[3]); k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mf=int(round(math.log(2)/p**3)); pool=allT[:max(mf,int(poolf*mf))]
fams=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in [pool[i] for i in rng.choice(len(pool),mf,replace=False)]]) for _ in range(4)]
pairs=list(itertools.combinations(range(4),2)); D=len(pairs)
hist={"X":np.zeros(2**D),"Y":np.zeros(2**D)}; B=10000
for law in "XY":
    for _ in range(M//B):
        G=rng.random((B,len(E)))<p
        if law=="Y":
            for t in range(B):
                K=sorted(rng.choice(n,k,replace=False))
                for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
        f=[(G[:,F[:,0]]&G[:,F[:,1]]&G[:,F[:,2]]).any(1) for F in fams]
        code=np.zeros(B,int)
        for d,(a,b) in enumerate(pairs): code|=((f[a]&f[b]).astype(int)<<d)
        hist[law]+=np.bincount(code,minlength=2**D)
PX=hist["X"]/M; PY=hist["Y"]/M; dP=PY-PX
bits=np.array([[(c>>d)&1 for d in range(D)] for c in range(2**D)])
q=bits.T@PX; a=bits.T@dP
cov=np.array([[ (bits[:,i]*bits[:,j])@PX - q[i]*q[j] for j in range(D)] for i in range(D)])
corr=cov/np.sqrt(np.outer(q*(1-q),q*(1-q)))
Rs={"OR":lambda x: int(x.any()), "AND":lambda x: int(x.all()), "MAJ3":lambda x: int(x.sum()>=3),
    "OR3AND":lambda x: int((x[0]&x[5]) | (x[1]&x[4]) | (x[2]&x[3]))}
tn,tw=np.polynomial.legendre.leggauss(32); tn=(tn+1)/2; tw=tw/2
print(f"n={n} M={M} pool={poolf} x family size {mf}: q = {np.round(q,3)}, a = {np.round(a,4)}, mean pairwise corr (X) = {(corr.sum()-D)/(D*D-D):.3f}  (s.e. diff ~{math.sqrt(0.5/M):.4f})")
for name,R in Rs.items():
    Rv=np.array([R(bits[c]) for c in range(2**D)])
    def v(T):
        mask=np.zeros(D,int); mask[list(T)]=1
        return sum(dP[c]*R(bits[c]*mask) for c in range(2**D))
    vals={T:v(T) for r in range(D+1) for T in itertools.combinations(range(D),r)}
    phi=np.zeros(D)
    for i in range(D):
        for T,val in vals.items():
            if i in T: continue
            Ti=tuple(sorted(T+(i,))); w=math.factorial(len(T))*math.factorial(D-1-len(T))/math.factorial(D)
            phi[i]+=w*(vals[Ti]-val)
    tot=vals[tuple(range(D))]
    # independent prediction
    def Rt(x):
        w=np.prod(np.where(bits==1,x,1-x),axis=1); return w@Rv
    def d1(x,i):
        x1=x.copy(); x0=x.copy(); x1[i]=1; x0[i]=0; return Rt(x1)-Rt(x0)
    phiI=np.array([sum(w*((q[i]+a[i])*d1(t*(q+a),i)-q[i]*d1(t*q,i)) for t,w in zip(tn,tw)) for i in range(D)])
    totI=Rt(q+a)-Rt(q)
    print(f"  R={name:6s} TRUE total={tot:+.4f} sum|phi'|={np.abs(phi).sum():.4f} (neg {int((phi<-1e-4).sum())})   INDEP total={totI:+.4f} sum|phi|={np.abs(phiI).sum():.4f}   2max(a/q)={2*max(a/q):.3f}")
