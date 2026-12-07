# Thread B (item 79, C1319): degree-corrected planted law and its monotone precision floors (coupled Monte Carlo).
# Law Yc: W ~ G(n,p); choose K (|K| = k) uniformly; force all pairs in K; delete each W-edge between K and V\K independently with
# prob r = (k-1)(1-p)/((n-k)p) (clique-vertex degree mean back to (n-1)p); add each non-edge inside V\K independently with prob s,
# s = k(n-k)p r / (2 C(n-k,2)(1-p)) (non-clique degree mean and total edge mean back to null). Compare with the dominated law Y0 = W + K.
# Coupling: X = W and Y = f(W) share W, so D(theta) = E[1{s(Y)>=theta} - 1{s(X)>=theta}] has low variance.
import numpy as np, sys, math, time
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1366)
n=int(sys.argv[1]); M=int(sys.argv[2]); p=0.5
def omega_t(n):
    k=2
    while math.comb(n,k+1)*p**math.comb(k+1,2)>=1: k+=1
    return k
k=omega_t(n)+1   # just above the clique number: CLIQUE_k separates with constant advantage
r=(k-1)*(1-p)/((n-k)*p); s=k*(n-k)*p*r/(2*math.comb(n-k,2)*(1-p))
iu=np.triu_indices(n,1)
def stats(A):
    A=A.astype(np.float32); deg=A.sum(1); C=A@A; tri_v=(C*A).sum(1)/2
    Cu=C[iu]
    return dict(edges=A.sum()/2, mindeg=deg.min(), maxdeg=deg.max(), maxcodeg=Cu.max(), mincodeg=Cu.min(),
                maxtri_v=tri_v.max(), tri=tri_v.sum()/3)
names=None; S={"X":[], "Y0":[], "Yc":[]}
t0=time.time()
for it in range(M):
    U=rng.random((n,n)); W=np.triu(U<p,1); W=W|W.T
    K=rng.choice(n,k,replace=False); inK=np.zeros(n,bool); inK[K]=True
    Y0=W.copy(); Y0[np.ix_(K,K)]=True; np.fill_diagonal(Y0,False)
    Yc=Y0.copy()
    cross=np.outer(inK,~inK); R=np.triu(rng.random((n,n)),1); R=R+R.T
    Yc[cross & (R<r)]=False; Yc[cross.T & (R<r)]=False
    outside=np.outer(~inK,~inK); R2=np.triu(rng.random((n,n)),1); R2=R2+R2.T
    add=outside & (R2<s); np.fill_diagonal(add,False); Yc=Yc|add
    for key,A in (("X",W),("Y0",Y0),("Yc",Yc)): S[key].append(stats(A))
names=list(S["X"][0].keys())
print(f"n={n} k={k} M={M} r={r:.4f} s={s:.5f} floor_ref k^2 sqrt(ln n)/n^1.5={k*k*math.sqrt(math.log(n))/n**1.5:.2e} time={time.time()-t0:.0f}s")
for nm in names:
    x=np.array([d[nm] for d in S["X"]])
    out=[]
    for key in ("Y0","Yc"):
        y=np.array([d[nm] for d in S[key]])
        best=(0,0,0)
        for th in np.unique(np.concatenate([x,y])):
            dif=(y>=th).astype(float)-(x>=th).astype(float)
            m=dif.mean(); se=dif.std()/math.sqrt(M)+1e-12
            if abs(m)>abs(best[0]): best=(m,se,th)
        out.append(f"{key}: adv={best[0]:+.4f}+-{best[1]:.4f} (th={best[2]:.0f})")
    print(f"  {nm:9s} "+"  ".join(out))
