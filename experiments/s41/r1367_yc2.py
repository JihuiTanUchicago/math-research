# Yc2 (C1319, second version): Yc of r1366 plus
#  (i) dispersion restore: each clique vertex u gets its own deletion rate r_u = r (1 + sigma Z_u) (clipped to [0, 2r]),
#      sigma chosen so that Var deg(u) matches the null (n-1)p(1-p) to leading order;
#  (ii) triangle correction: outside additions tilted towards low-codegree pairs, prob s * exp(-lam (c_xy - mean)) / normaliser,
#      lam = d_tri / (#additions * Var codeg) with d_tri the exact excess of Yc (r1367_moments.py).
# Coupled Monte Carlo against X = W, same estimator as r1366; also prints mean shifts of tri, deg2, cod2 in null-sd units.
import numpy as np, sys, math
sys.path.insert(0,"experiments/s41"); from r1367_moments import moments, law
n=int(sys.argv[1]); M=int(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); p=0.5
k={100:10,200:12,400:14,800:15}[n]
r=(k-1)*(1-p)/((n-k)*p); s=k*(n-k)*p*r/(2*math.comb(n-k,2)*(1-p))
a,b=law(n,k,p,r,s); dtri=moments(n,k,a,b)['tri']-moments(n,k,p,p,inside=p)['tri']
nadd=math.comb(n-k,2)*(1-p)*s; varc=(n-2)*p*p*(1-p*p); lam=dtri/(nadd*varc)
a_=p*(1-r); diffvar=(n-1)*p*(1-p)-(n-k)*a_*(1-a_); sigma=math.sqrt(max(diffvar,0))/((n-k)*p*r)
iu=np.triu_indices(n,1)
def stats(A):
    A=A.astype(np.float32); deg=A.sum(1); C=A@A; tri_v=(C*A).sum(1)/2; Cu=C[iu]
    return dict(edges=A.sum()/2, mindeg=deg.min(), maxdeg=deg.max(), maxcodeg=Cu.max(), mincodeg=Cu.min(),
                maxtri_v=tri_v.max(), tri=tri_v.sum()/3, deg2=float((deg.astype(np.float64)**2).sum()), cod2=float((Cu.astype(np.float64)**2).sum()))
SX=[];SY=[]
for it in range(M):
    U=rng.random((n,n)); W=np.triu(U<p,1); W=W|W.T
    K=rng.choice(n,k,replace=False); inK=np.zeros(n,bool); inK[K]=True; out=np.where(~inK)[0]
    Y=W.copy(); Y[np.ix_(K,K)]=True; np.fill_diagonal(Y,False)
    ru=np.clip(r*(1+sigma*rng.standard_normal(k)),0,2*r)
    R=rng.random((k,n-k)); kill=(R<ru[:,None]) & Y[np.ix_(K,out)]
    sub=Y[np.ix_(K,out)]; sub[kill]=False; Y[np.ix_(K,out)]=sub; Y[np.ix_(out,K)]=sub.T
    O=Y[np.ix_(out,out)].astype(np.float32); Co=O@O  # codegrees inside the outside block (dominant part)
    Cfull=(Y.astype(np.float32)@Y.astype(np.float32))[np.ix_(out,out)]
    m=n-k; ti=np.triu_indices(m,1); nonedge=~Y[np.ix_(out,out)][ti]
    c=Cfull[ti][nonedge]; w=np.exp(-lam*(c-c.mean())); w=w/w.mean()
    prob=np.clip(s*w,0,1); add=rng.random(prob.size)<prob
    ii=ti[0][nonedge][add]; jj=ti[1][nonedge][add]
    Y[out[ii],out[jj]]=True; Y[out[jj],out[ii]]=True
    SX.append(stats(W)); SY.append(stats(Y))
print(f"n={n} k={k} M={M} r={r:.4f} sigma={sigma:.3f} s={s:.5f} lam={lam:.4f} (exact Yc tri excess {dtri:.1f})")
for nm in SX[0]:
    x=np.array([d[nm] for d in SX]); y=np.array([d[nm] for d in SY])
    if nm in ("tri","deg2","cod2","edges"):
        print(f"  mean shift {nm}: {(y.mean()-x.mean()):+.2f} = {(y.mean()-x.mean())/x.std():+.4f} null sd (+- {math.sqrt(y.var()/M+x.var()/M)/x.std():.4f})")
    if nm in ("deg2","cod2"): continue
    best=(0,0,0)
    for th in np.unique(np.concatenate([x,y])):
        dif=(y>=th).astype(float)-(x>=th).astype(float); mm=dif.mean()
        if abs(mm)>abs(best[0]): best=(mm,dif.std()/math.sqrt(M),th)
    print(f"  {nm:9s} Yc2 max adv={best[0]:+.4f}+-{best[1]:.4f}")
