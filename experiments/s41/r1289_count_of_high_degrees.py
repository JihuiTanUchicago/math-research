# Candidate with non-smooth outer threshold law: g = [#{v : deg v >= d} >= s] (poly-size monotone: sorting networks).
# The outer threshold r = s - Z(W), Z(W) = number of vertices of degree >= d, is Poisson-like (non-smooth); the inner thresholds
# d - deg(x) are smooth. Signed vs absolute U-expansion tail, Monte Carlo (same estimator as r1284).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1289)
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=int(sys.argv[3]); s_thr=int(sys.argv[4]); kappa=6.0; p=0.5
sec=[]
for t in range(400):
    A=np.triu(rng.random((n,n))<p,1); dg=np.sort((A|A.T).sum(1)); sec.append(dg[-s_thr])
d=int(np.median(sec))+1
T=[]
for t in range(S):
    A=np.triu(rng.random((n,n))<p,1); A=A|A.T; deg=A.sum(1)
    Z=int((deg>=d).sum())
    K=np.nonzero(rng.random(n)<kappa/n)[0]; k=len(K)
    if k<v0 or Z>=s_thr: T.append(0.0); continue
    if (deg[K]+k-1<d).all(): T.append(0.0); continue
    def f(U):
        dd={x:0 for x in U}
        for x,y in itertools.combinations(U,2):
            if not A[x,y]: dd[x]+=1; dd[y]+=1
        z=Z+sum(1 for x,c in dd.items() if deg[x]<d and deg[x]+c>=d)
        return int(z>=s_thr)
    tail=f(list(K))
    for j in range(v0):
        coef=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
        for U in itertools.combinations(K,j): tail-=coef*f(list(U))
    T.append(float(tail))
T=np.array(T); N=n*(n-1)//2
print(f"n={n} s={s_thr} d={d} v0={v0} S={S}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
