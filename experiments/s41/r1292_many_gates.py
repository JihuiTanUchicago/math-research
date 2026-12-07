# Many gates: g = [#{i <= k : deg(i) >= d} >= s], vertices 1..k fixed, d = median degree, s = ceil(k/2).
# Signed vs absolute U-expansion tail and the number of ACTIVE gates (gates that change value on some U inside K).
import numpy as np, itertools, math, sys
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=int(sys.argv[3]); kappa=6.0; p=0.5
N=n*(n-1)//2
for k in [5,10,20,40]:
    rr=np.random.default_rng(1292+k); d=(n-1)//2+1; s=(k+1)//2
    T=[]; act=[]
    for t in range(S):
        A=np.triu(rr.random((n,n))<p,1); A=A|A.T; deg=A.sum(1)
        K=np.nonzero(rr.random(n)<kappa/n)[0]; kk=len(K)
        base=int((deg[:k]>=d).sum())
        # active gates: i < k, i in K, deg(i) < d, deg(i) + (absent K-neighbours) >= d
        a=[x for x in K if x<k and deg[x]<d and deg[x]+sum(1 for y in K if y!=x and not A[x,y])>=d]
        act.append(len(a))
        if kk<v0 or len(a)==0 or base+len(a)<s or base>=s: T.append(0.0); continue
        def f(U):
            dd={}
            for x,y in itertools.combinations(U,2):
                if not A[x,y]: dd[x]=dd.get(x,0)+1; dd[y]=dd.get(y,0)+1
            z=base+sum(1 for x in a if x in dd and deg[x]+dd[x]>=d)
            return int(z>=s)
        tail=f(list(K))
        for j in range(v0):
            coef=(-1)**(v0-1-j)*math.comb(kk-j-1,v0-1-j)
            for U in itertools.combinations(K,j): tail-=coef*f(list(U))
        T.append(float(tail))
    T=np.array(T); act=np.array(act)
    print(f"k={k} s={s} d={d} v0={v0} S={S}: Pr[active>=1]={np.mean(act>=1):.4g} Pr[active>=2]={np.mean(act>=2):.4g} Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
