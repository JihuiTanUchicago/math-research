# Two-level gates (not plain count thresholds): G2 = [exists x: deg x >= d and tri(x) >= t], G3 = [#{x: deg x >= d and tri(x) >= t} >= 3].
# W ~ G(n, 1/2), K ~ Bin(n, kappa/n), signed vs absolute U-expansion tail (truncated Moebius), v0 = 5. Only (W, K) with f non-constant
# on subsets of K are expanded (monotone: f(empty) = f(K) means constant).
import numpy as np, itertools, math, sys
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=5; kappa=6.0
rng=np.random.default_rng(1310)
def stats(A):
    Af=A.astype(np.float64); deg=A.sum(1); tri=np.einsum('ij,jk,ki->i',Af,Af,Af)/2
    return deg,tri
def score(A,d,t,mode):
    deg,tri=stats(A); c=int(((deg>=d)&(tri>=t)).sum())
    return int(c>=1) if mode=='G2' else int(c>=3)
# pilot to set d, t
pil=[]
for s in range(300):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; pil.append(stats(A))
d=int(np.median([np.sort(dg)[-5] for dg,_ in pil]))
tt=[np.sort(tr[dg>=d])[-1] if (dg>=d).any() else 0 for dg,tr in pil]
t3=[np.sort(tr[dg>=d])[-3] if (dg>=d).sum()>=3 else 0 for dg,tr in pil]
N=n*(n-1)//2
for mode,t in [('G2',int(np.median(tt))+1),('G3',int(np.median(t3))+1)]:
    T=[]; nonc=0
    for s in range(S):
        A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T
        K=np.nonzero(rng.random(n)<kappa/n)[0].tolist(); k=len(K)
        if k<v0: T.append(0.0); continue
        def f(U):
            B=A.copy()
            for x,y in itertools.combinations(U,2): B[x,y]=B[y,x]=True
            return score(B,d,t,mode)
        if f(K)==f([]): T.append(0.0); continue
        nonc+=1
        fv={}
        for j in range(k+1):
            for U in itertools.combinations(K,j): fv[U]=f(U)
        tail=fv[tuple(K)]
        for U,val in fv.items():
            j=len(U)
            if j<v0 and val: tail-=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
        T.append(float(tail))
    T=np.array(T)
    print(f"{mode} n={n} d={d} t={t} S={S}: Pr[non-constant]={nonc/S:.4g} Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g}")
