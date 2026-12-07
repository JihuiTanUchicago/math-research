# C1306 test: g = [#{i : |E(S_i) cap X| >= theta_i} >= T], m random half-subsets S_i; signed vs absolute U-expansion tail.
# usage: python3 r1322_majmaj_tail.py n m S seed
import numpy as np, itertools, math, sys
n=int(sys.argv[1]); m=int(sys.argv[2]); S=int(sys.argv[3]); seed=int(sys.argv[4]); v0=int(sys.argv[5]) if len(sys.argv)>5 else 5; kappa=6.0
rng=np.random.default_rng(seed)
Sm=(rng.random((m,n))<0.5)
iu=np.triu_indices(n,1); inS=(Sm[:,iu[0]]&Sm[:,iu[1]]).astype(np.int32)   # (m, N) pair membership
def counts(X): return inS@X.astype(np.int32)
pil=np.array([counts(rng.random(len(iu[0]))<0.5) for _ in range(200)])
theta=np.median(pil,axis=0)+1
T=int(np.median((pil>=theta).sum(1)))+1
rng=np.random.default_rng(int(sys.argv[6]))
N=n*(n-1)//2; pidx={(a,b):i for i,(a,b) in enumerate(zip(*iu))}
res=[]; nonc=0
for s in range(S):
    X=rng.random(N)<0.5; base=counts(X)
    K=sorted(np.nonzero(rng.random(n)<kappa/n)[0].tolist()); k=len(K)
    if k<v0: res.append(0.0); continue
    absent=[pidx[(a,b)] for a,b in itertools.combinations(K,2) if not X[pidx[(a,b)]]]
    def f(U):
        Us=set(U); add=[pidx[(a,b)] for a,b in itertools.combinations(sorted(Us),2) if not X[pidx[(a,b)]]]
        c=base+ (inS[:,add].sum(1) if add else 0)
        return int((c>=theta).sum()>=T)
    if f(K)==f([]): res.append(0.0); continue
    nonc+=1
    fv={U:f(U) for j in range(k+1) for U in itertools.combinations(K,j)}
    tail=fv[tuple(K)]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: tail-=(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    res.append(float(tail))
r=np.array(res); E=r.mean(); se=r.std()/np.sqrt(S); A=np.abs(r).mean()
print(f"majmaj n={n} m={m} v0={v0} T={T} S={S}: Pr[nonconst]={nonc/S:.4g} N*E[tail]={N*E:.4g} (se {N*se:.3g}, {abs(E)/max(se,1e-12):.1f} se) N*E|tail|={N*A:.4g} ratio={abs(E)/max(A,1e-12):.3f}",flush=True)
