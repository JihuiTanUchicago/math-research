# Signed vs absolute tail of the vertex-moment (U-)expansion for g = [max degree >= d], W ~ G(n, 1/2), K ~ Bin(n, kappa/n) vertices.
# For f(U) = g(W + E(U)), U inside K, k = |K|: sum_{|U| >= v0} mu_f(U) = f(K) - sum_{|U'| < v0} f(U') (-1)^(v0-1-|U'|) C(k-|U'|-1, v0-1-|U'|)
# (truncated Moebius inversion; for k < v0 the tail is 0). We estimate E[tail], E[|tail|], and the event {tail != 0}.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1284)
n=int(sys.argv[1]) if len(sys.argv)>1 else 100; S=int(sys.argv[2]) if len(sys.argv)>2 else 20000
kappa=6.0; v0=int(sys.argv[3]) if len(sys.argv)>3 else 3; p=0.5
# median of max degree
md=[]
for s in range(400):
    A=np.triu(rng.random((n,n))<p,1); md.append((A|A.T).sum(1).max())
d=int(np.median(md))+1
T=[];
for s in range(S):
    A=np.triu(rng.random((n,n))<p,1); A=A|A.T; deg=A.sum(1)
    K=np.nonzero(rng.random(n)<kappa/n)[0]; k=len(K)
    if k<v0 or deg.max()<d-k+1: T.append(0.0); continue
    def f(U):
        dd={}
        for x,y in itertools.combinations(U,2):
            if not A[x,y]:
                dd[x]=dd.get(x,0)+1; dd[y]=dd.get(y,0)+1
        top=deg.max()>=d
        return 1 if top or any(deg[x]+c>=d for x,c in dd.items()) else 0
    if deg.max()>=d: T.append(0.0); continue   # f identically 1: all Moebius terms of size >= 1 vanish
    tail=f(list(K))
    for j in range(v0):
        coef=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
        for U in itertools.combinations(K,j):
            tail-=coef*f(list(U))
    T.append(float(tail))
T=np.array(T); N=n*(n-1)//2
print(f"n={n} S={S} d={d} kappa={kappa} v0={v0}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} "
      f"(se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g} cancellation ratio |E tail|/E|tail|={abs(T.mean())/max(np.abs(T).mean(),1e-12):.3g}")
