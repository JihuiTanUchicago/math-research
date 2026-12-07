# C1299 test: G4 = [exists x: deg x >= d AND tri(x) >= t AND c4(x) >= u] (three statistics at one vertex). Signed vs absolute U-expansion
# tail; usage: python3 r1312_g4.py n S v0 seed
import numpy as np, itertools, math, sys
n=int(sys.argv[1]); S=int(sys.argv[2]); v0=int(sys.argv[3]); seed=int(sys.argv[4]); kappa=6.0
rng=np.random.default_rng(seed)
def stats(A):
    Af=A.astype(np.float64); deg=Af.sum(1); A2=Af@Af
    tri=np.einsum('ij,ji->i',A2,Af)/2
    A4=np.einsum('ij,ji->i',A2,A2)
    c4=(A4-deg**2-(Af@(deg-1)))/2
    return deg,tri,c4
pil=[]
for s in range(300):
    A=np.triu(rng.random((n,n))<0.5,1); A=A|A.T; pil.append(stats(A))
d=int(np.median([np.sort(dg)[-5] for dg,_,_ in pil]))
t=int(np.median([np.sort(tr[dg>=d])[-2] if (dg>=d).sum()>=2 else 0 for dg,tr,_ in pil]))
u=int(np.median([c4[(dg>=d)&(tr>=t)].max() if ((dg>=d)&(tr>=t)).any() else 0 for dg,tr,c4 in pil]))+1
def G(A):
    dg,tr,c4=stats(A); return int(((dg>=d)&(tr>=t)&(c4>=u)).any())
N=n*(n-1)//2; T=[]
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
T=np.array(T); E=T.mean(); se=T.std()/np.sqrt(S); A_=np.abs(T).mean()
print(f"G4 n={n} v0={v0} d={d} t={t} u={u} S={S}: Pr[tail!=0]={np.mean(T!=0):.4g} N*E[tail]={N*E:.4g} (se {N*se:.3g}, {abs(E)/max(se,1e-12):.1f} se) N*E|tail|={N*A_:.4g} ratio={abs(E)/max(A_,1e-12):.3f}",flush=True)
