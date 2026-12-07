# (1) Null control for the threshold-max estimator of r1366: Y = W with P random pairs resampled (exactly G(n,p)),
#     P chosen so the expected number of changed pairs equals that of Yc; same statistics, same estimator.
# (2) Null standard deviations of sum deg^2 and sum codeg^2 (for the exact mean shifts of r1367_moments.py).
import numpy as np, sys, math
n=int(sys.argv[1]); M=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); p=0.5
k={200:12,400:14,800:15}[n]; r=(k-1)*(1-p)/((n-k)*p); s=k*(n-k)*p*r/(2*math.comb(n-k,2)*(1-p))
changed=math.comb(k,2)*(1-p)+k*(n-k)*p*r+math.comb(n-k,2)*(1-p)*s
P=int(round(2*changed))   # each resampled pair changes with prob 2p(1-p) = 1/2
iu=np.triu_indices(n,1); NP=len(iu[0])
def stats(A):
    A=A.astype(np.float32); deg=A.sum(1); C=A@A; tri_v=(C*A).sum(1)/2; Cu=C[iu]
    return dict(edges=A.sum()/2, mindeg=deg.min(), maxdeg=deg.max(), maxcodeg=Cu.max(), mincodeg=Cu.min(),
                maxtri_v=tri_v.max(), tri=tri_v.sum()/3, deg2=(deg**2).sum(), cod2=(Cu.astype(np.float64)**2).sum())
SX=[];SY=[]
for it in range(M):
    U=rng.random((n,n)); W=np.triu(U<p,1); W=W|W.T
    Y=W.copy(); sel=rng.choice(NP,P,replace=False); new=rng.random(P)<p
    Y[iu[0][sel],iu[1][sel]]=new; Y[iu[1][sel],iu[0][sel]]=new
    SX.append(stats(W)); SY.append(stats(Y))
print(f"n={n} M={M} resampled pairs P={P}")
for nm in SX[0]:
    x=np.array([d[nm] for d in SX]); y=np.array([d[nm] for d in SY])
    if nm in ("deg2","cod2"): print(f"  null sd {nm}: {x.std():.1f}"); continue
    best=(0,0)
    for th in np.unique(np.concatenate([x,y])):
        dif=(y>=th).astype(float)-(x>=th).astype(float); m=dif.mean()
        if abs(m)>abs(best[0]): best=(m,dif.std()/math.sqrt(M))
    print(f"  {nm:9s} null-control max adv={best[0]:+.4f}+-{best[1]:.4f}")
