# Round 1246: C1243'' on random monotone DNFs and CNFs, M = 12..20 (exact via level counts over all 2^M points).
# Ratio R = |phi''| q(1-q) / (phi' sqrt(M (1 + log^+(M/phi'^2)))) maximised over q in (0,1) (grid of 197 points).
import numpy as np, math, time
rng=np.random.default_rng(1246); out=[]
qs=np.linspace(0.01,0.99,197)
def ratio_from_counts(C,M):
    best=(0,None); k=np.arange(M+1)
    for q in qs:
        base=q**k*(1-q)**(M-k); u=k/q-(M-k)/(1-q)
        d1=float(C@(base*u)); d2=float(C@(base*(u*u-k/q**2-(M-k)/(1-q)**2)))
        if d1<=1e-14: continue
        L=1+max(0.0,math.log(M/d1**2)); r=abs(d2)*q*(1-q)/(d1*math.sqrt(M*L))
        if r>best[0]: best=(r,q)
    return best
gworst=(0,None)
for M in (12,16,20):
    t0=time.time(); X=np.arange(1<<M,dtype=np.int64); lv=np.zeros(1<<M,dtype=np.int64)
    for b in range(M): lv+=(X>>b)&1
    worst=(0,None)
    for trial in range(60 if M==20 else 150):
        kind=rng.choice(['dnf','cnf']); T=int(rng.integers(1,3*M)); w_lo,w_hi=1,int(rng.integers(1,M//2+1))
        terms=[]
        for _ in range(T):
            w=int(rng.integers(w_lo,w_hi+1)); vs=rng.choice(M,w,replace=False); terms.append(int(sum(1<<int(v) for v in vs)))
        if kind=='dnf':
            g=np.zeros(1<<M,dtype=bool)
            for t in terms: g|=(X&t)==t
        else:
            g=np.ones(1<<M,dtype=bool)
            for t in terms: g&=(X&t)!=0
        C=np.bincount(lv[g],minlength=M+1).astype(np.float64)
        r,q=ratio_from_counts(C,M)
        if r>worst[0]: worst=(r,(kind,T,w_hi,q))
    line=f"M={M}: worst ratio {worst[0]:.4f} at {worst[1]} ({time.time()-t0:.0f}s)"
    out.append(line); print(line,flush=True)
    if worst[0]>gworst[0]: gworst=(worst[0],M,worst[1])
out.append(f"overall worst {gworst}"); print(out[-1])
open('experiments/s41/r1246_out.txt','w').write("\n".join(out)+"\n")
