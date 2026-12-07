# Profile scale of per-vertex and two-level statistics. Part A (exact, mpmath): max-degree threshold, Poisson model
#   a(i) = 1 - exp(-Lambda(i)), Lambda(i) = (n - i) q_{n-1}(d) + i q_{n-i}(d - (i - 1))  [planted vertex: Bin(n-i,1/2) + (i-1)],
# non-planted vertices also gain nothing (edges inside K only). Newton error vs allowance (1 + I)/N, I = Russo sum (d a/dp at p = 1/2).
# Part B (Monte Carlo): majority of m subset-edge-count majorities, nested planting, smooth outer threshold window; profile a(i) and the
# normalised differences |Delta^u a(0)| / delta, u = 2, 3, 4, 5, giving a scale estimate s = sqrt(|Delta^2| / |Delta^4|) (for a(i) ~ G(c i^2)).
import sys, math
if sys.argv[1]=="A":
    import mpmath as mp; mp.mp.dps=60
    def q(N,d,p):   # Pr[Bin(N,p) >= d], direct summation of the upper tail
        if d<=0: return mp.mpf(1)
        t=mp.binomial(N,d)*p**d*(1-p)**(N-d); tot=mp.mpf(0); j=d
        while j<=N and t>tot*mp.mpf(10)**-70:
            tot+=t; t=t*(N-j)/(j+1)*p/(1-p); j+=1
        return tot
    def newton(a,k,v0):
        return a[k]-sum(a[i]*mp.fprod([mp.mpf(k-j)/(i-j) for j in range(v0) if j!=i]) for i in range(v0))
    for n in [10**3,10**4,10**5,10**6]:
        N=n*(n-1)//2; p=mp.mpf(1)/2; k=int(round(2*math.log(n)))
        # d with Pr[maxdeg >= d] closest to 1/2
        lo,hi=n//2,n-1
        while hi-lo>1:
            mid=(lo+hi)//2
            if 1-mp.exp(-n*q(n-1,mid,p))>0.5: lo=mid
            else: hi=mid
        d=hi
        prof=lambda i,pp: 1-mp.exp(-((n-i)*q(n-1,d,pp)+i*q(n-i,d-(i-1),pp)))
        a=[prof(i,p) for i in range(k+1)]
        h=mp.mpf(10)**-12; I=(prof(0,p+h)-prof(0,p-h))/(2*h)
        # scale: fit a(i) - a(0) on i in [2, k] by c (exp(lam i) - 1) i proxy: report ratio of second differences
        e=[newton(a,k,v0) for v0 in [3,5,7]]
        print(f"max-degree n={n} k={k} d={d}: delta={mp.nstr(a[k]-a[0],3)} I={mp.nstr(I,4)} N|err|/(1+I) v0=3,5,7: "+", ".join(mp.nstr(abs(x)*N/(1+I),3) for x in e))
else:
    import numpy as np
    n=int(sys.argv[2]); m=int(sys.argv[3]); S=int(sys.argv[4]); k=int(sys.argv[5]); rng=np.random.default_rng(int(sys.argv[6]))
    P=np.zeros((m,n)); 
    for j in range(m): P[j,rng.choice(n,n//2,replace=False)]=1
    def G():
        U=np.triu(rng.random((n,n))<0.5,1); return (U|U.T).astype(float)
    def inner(A): return ((P@A)*P).sum(1)/2
    pil=np.array([inner(G()) for _ in range(400)]); theta=np.median(pil,0)+1
    outs=np.array([(inner(G())>=theta).sum() for _ in range(400)]); med=np.median(outs); w=max(2.0,outs.std())
    prof=np.zeros((S,k+1)); edg=np.zeros((S,k+1)); emed=None
    for s in range(S):
        A=G(); order=rng.permutation(n)[:k]
        for i in range(k+1):
            if i>=2: x=order[i-1]; A[x,order[:i-1]]=1; A[order[:i-1],x]=1
            c=(inner(A)>=theta).sum(); prof[s,i]=min(1,max(0,(c-(med-w/2))/w))
            edg[s,i]=A.sum()/2
    a=prof.mean(0); se=prof.std(0)/math.sqrt(S)
    D=[sum((-1)**(u-i)*math.comb(u,i)*prof[:,i] for i in range(u+1)) for u in range(6)]
    print(f"majmaj n={n} m={m} S={S} k={k}: a(0)={a[0]:.4f} a(k)={a[k]:.4f} delta={a[k]-a[0]:.4f} (se {se[k]:.4f})")
    for u in range(2,6): print(f"   Delta^{u} a(0) = {D[u].mean():+.3e} (se {D[u].std()/math.sqrt(S):.1e})")
    d2=D[2].mean(); d4=D[4].mean()
    print(f"   scale estimate s = sqrt(|D2|/|D4|) = {math.sqrt(abs(d2/d4)) if d4!=0 else float('inf'):.2f}")
