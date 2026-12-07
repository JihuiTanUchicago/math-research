# Approximate lattice: g = [2 E(W) + X(W) >= theta], theta odd near 2 E[E], X = [maxdeg >= d'] rare-ish. Monotone (threshold of a monotone
# integer combination). Signed vs absolute U-expansion tail, Monte Carlo; also the two pure parts for comparison.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1291)
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=int(sys.argv[3]); kappa=6.0; p=0.5
N=n*(n-1)//2; md=[]
for t in range(400):
    A=np.triu(rng.random((n,n))<p,1); md.append((A|A.T).sum(1).max())
dX=int(np.quantile(md,0.9))+1
theta=2*(N//2)+1
for mode in ['2E+X','E-only','X-only']:
    T=[]; rr=np.random.default_rng(7)
    for t in range(S):
        A=np.triu(rr.random((n,n))<p,1); A=A|A.T; deg=A.sum(1); E=int(A.sum()//2)
        K=np.nonzero(rr.random(n)<kappa/n)[0]; k=len(K)
        if k<v0: T.append(0.0); continue
        X0=deg.max()>=dX
        def f(U):
            dd={}; e=0
            for x,y in itertools.combinations(U,2):
                if not A[x,y]: e+=1; dd[x]=dd.get(x,0)+1; dd[y]=dd.get(y,0)+1
            X=X0 or any(deg[x]+c>=dX for x,c in dd.items())
            if mode=='2E+X': return int(2*(E+e)+int(X)>=theta)
            if mode=='E-only': return int(2*(E+e)>=theta+1)
            return int(X)
        if f(list(K))==f([]): 
            # tail can still be nonzero only if f is nonconstant on subsets; f monotone so f(K)=f(empty) means constant
            T.append(0.0); continue
        tail=f(list(K))
        for j in range(v0):
            coef=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
            for U in itertools.combinations(K,j): tail-=coef*f(list(U))
        T.append(float(tail))
    T=np.array(T)
    print(f"{mode}: n={n} theta={theta} dX={dX} v0={v0} S={S}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
