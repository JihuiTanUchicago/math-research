# Stress test of the flip bound C1308: for monotone statistics S (circuit m = [S >= theta]), compare the flip mass of the planted set E(K)
# with that of the same number M of uniformly random absent pairs. Flip mass is averaged over thresholds theta in a window around the
# null median (width w): F = E[ |[S(W), S(W+X)) cap window| ] / w. Ratio R = F_clique / F_random; N F_clique / (1 + I) ~ M R by Russo.
import numpy as np, sys, math, time
def stats(A):
    deg=A.sum(1); A2=A@A; np.fill_diagonal(A2,0)
    tri=(A2*A).sum(1)//2
    out={}
    out['a_cnt_deg']=int((deg>=dthr).sum())
    out['b_maxcodeg']=int(A2.max())
    out['c_maxtri']=int(tri.max())
    T=deg>=dtop; out['d_top_nbrs']=int((A[:,T]).sum(1).max())
    out['e_edges']=int(deg.sum()//2)
    return out
n=int(sys.argv[1]); S=int(sys.argv[2]); seed=int(sys.argv[3]); rng=np.random.default_rng(seed)
kappa=math.log(n); p=0.5
def G():
    U=np.triu(rng.random((n,n))<p,1); return (U|U.T).astype(np.int32)
# pilot: thresholds for degree statistics
pil=[G() for _ in range(20)]; degs=np.concatenate([a.sum(1) for a in pil])
dthr=int(np.quantile(degs,0.95)); dtop=int(np.quantile(degs,1-1/math.sqrt(n)))
null=[stats(a) for a in pil]
keys=list(null[0].keys()); med={k:np.median([s[k] for s in null]) for k in keys}; sd={k:max(1.0,np.std([s[k] for s in null])) for k in keys}
w={k:max(1,int(round(sd[k]))) for k in keys}
Fc={k:0.0 for k in keys}; Fr={k:0.0 for k in keys}; Ms=0
def win(k,a,b):
    lo=med[k]-w[k]/2; hi=med[k]+w[k]/2
    return max(0.0,min(b,hi)-max(a,lo))/w[k]
t0=time.time()
for s in range(S):
    A=G(); K=np.flatnonzero(rng.random(n)<kappa/n)
    B=A.copy(); B[np.ix_(K,K)]=1; np.fill_diagonal(B,0)
    M=int((B-A).sum()//2); Ms+=M
    C=A.copy()
    if M>0:
        iu=np.flatnonzero(np.triu(1-A,1).ravel()); pick=rng.choice(iu,M,replace=False); r,c=np.unravel_index(pick,(n,n)); C[r,c]=1; C[c,r]=1
    s0=stats(A); s1=stats(B); s2=stats(C)
    for k in keys: Fc[k]+=win(k,s0[k],s1[k]); Fr[k]+=win(k,s0[k],s2[k])
print(f"n={n} S={S} kappa={kappa:.2f} mean M={Ms/S:.2f} dthr={dthr} dtop={dtop} time={time.time()-t0:.0f}s")
for k in keys:
    fc=Fc[k]/S; fr=Fr[k]/S
    print(f"  {k}: F_clique={fc:.4g} F_random={fr:.4g} ratio={fc/fr if fr>0 else float('nan'):.3g}  (window {w[k]})")
