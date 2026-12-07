# C1298: scaling of the signed tail of G2 = [exists x: deg x >= d and tri(x) >= t] with n; allowance tau (1 + Delta I(G2)) / N.
# usage: python3 r1311_g2_scaling.py n S v0 seed
import numpy as np, itertools, math, sys
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=int(sys.argv[3]); seed=int(sys.argv[4]); kappa=6.0; tau=1.0; Delta=0.1
rng=np.random.default_rng(seed)
def stats(A):
    Af=A.astype(np.float64); return A.sum(1), np.einsum('ij,jk,ki->i',Af,Af,Af)/2
pil=[]
for s in range(300):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; pil.append(stats(A))
d=int(np.median([np.sort(dg)[-5] for dg,_ in pil]))
t=int(np.median([tr[dg>=d].max() if (dg>=d).any() else 0 for dg,tr in pil]))+1
def G(A):
    dg,tr=stats(A); return int(((dg>=d)&(tr>=t)).any())
# influence: I = N * Pr[random pair e pivotal]
N=n*(n-1)//2; piv=0; M=3000
for s in range(M):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T
    a,b=rng.choice(n,2,replace=False)
    A1=A.copy(); A1[a,b]=A1[b,a]=True; A0=A.copy(); A0[a,b]=A0[b,a]=False
    piv+=G(A1)!=G(A0)
I=N*piv/M
T=[]
for s in range(S):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T
    K=np.nonzero(rng.random(n)<kappa/n)[0].tolist(); k=len(K)
    if k<v0: T.append(0.0); continue
    def f(U):
        B=A.copy()
        for x,y in itertools.combinations(U,2): B[x,y]=B[y,x]=True
        return G(B)
    if f(K)==f([]): T.append(0.0); continue
    fv={U:f(U) for j in range(k+1) for U in itertools.combinations(K,j)}
    tail=fv[tuple(K)]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: tail-=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    T.append(float(tail))
T=np.array(T); allow=tau*(1+Delta*I)
print(f"G2 n={n} v0={v0} d={d} t={t} S={S}: I(G2)~{I:.2f} N*E[tail]={N*T.mean():.4g} (se {N*T.std()/np.sqrt(S):.3g}) N*E|tail|={N*np.abs(T).mean():.4g} "
      f"allowance N*tau(1+Delta I)={allow:.3g} ratio signed/allowance={N*T.mean()/allow:.3g} (se {N*T.std()/np.sqrt(S)/allow:.2g})",flush=True)
