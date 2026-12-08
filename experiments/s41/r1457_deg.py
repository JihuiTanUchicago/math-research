# Round 1457: exact planted/null slice at n = 7, k = 3, m = 6 (p ~ 0.29): TV distance, best GF(2) polynomials of degree <= 1, 2, 3
# (degree 1 exact over all characters; degree 2-3 by randomized local search), and the triangle-count parity (degree C(k,2) = 3).
import numpy as np, itertools, math
rng=np.random.default_rng(1457)
n,k,m=7,3,6
E=list(itertools.combinations(range(n),2)); M=len(E); idx={e:i for i,e in enumerate(E)}
G=np.array([np.isin(np.arange(M),c) for c in itertools.combinations(range(M),m)])  # all slice graphs
N=len(G); muX=np.full(N,1/N)
cnt=np.zeros(N)
for K in itertools.combinations(range(n),k):
    EK=[idx[e] for e in itertools.combinations(K,2)]; cnt+=G[:,EK].all(1)
muY=cnt/cnt.sum(); D=muY-muX
print(f"n={n} k={k} m={m}: {N} slice graphs; TV(X,Y)={0.5*np.abs(D).sum():.4f}")
mons={1:[(i,) for i in range(M)],2:list(itertools.combinations(range(M),2)),3:list(itertools.combinations(range(M),3))}
cols={d:np.array([G[:,list(mn)].all(1) for mn in mons[d]]).T for d in mons}
def adv(vals): return 0.5*abs(np.dot(D,1-2*vals))   # P(Y: P=1)-P(X: P=1) in absolute value = |E_D[(-1)^P]|/2
# degree 1: characters chi_S for all S (2^21) is too many; use: best linear = max over S, computed by Walsh transform on D pushed to edge space
# exact: sum_x D(x)(-1)^{<S,x>} for all S via fast Walsh-Hadamard on the 2^21 cube
f=np.zeros(1<<M)
codes=(G.astype(np.int64)*(1<<np.arange(M))).sum(1); np.add.at(f,codes,D)
h=1
while h<len(f):
    f=f.reshape(-1,2*h); a=f[:,:h].copy(); b=f[:,h:].copy(); f[:,:h]=a+b; f[:,h:]=a-b; f=f.reshape(-1); h*=2
print(f"best degree-1 GF(2) polynomial (character): adv={0.5*np.abs(f[1:]).max():.4f}")
def local(maxd,restarts=40,steps=3000):
    C=np.concatenate([cols[d] for d in range(1,maxd+1)],axis=1); best=0
    for r in range(restarts):
        coef=rng.random(C.shape[1])<0.02; vals=(C[:,coef].sum(1)%2).astype(np.int8); cur=adv(vals)
        for s in range(steps):
            j=rng.integers(C.shape[1]); nv=vals^C[:,j]; a=adv(nv)
            if a>=cur: vals,cur=nv,a; coef[j]^=True
        best=max(best,cur)
    return best
print(f"degree<=2 local search: adv={local(2):.4f}")
print(f"degree<=3 local search: adv={local(3,20,3000):.4f}")
tri=np.zeros(N,np.int64)
for c in itertools.combinations(range(n),3): tri+=G[:,[idx[e] for e in itertools.combinations(c,2)]].all(1)
print(f"triangle-count parity (degree 3 = C(k,2)): adv={adv((tri%2).astype(np.int8)):.4f};  [tri>=1] (not low degree): adv={adv((tri>=1).astype(np.int8)):.4f}")
