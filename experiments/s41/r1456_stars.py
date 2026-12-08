# Round 1456: exact GF(2) star biases Delta(K_{1,t}) on the planted slice at k = n^delta, and degree-bit parities.
from mpmath import mp, mpf, binomial as B, log, exp
import numpy as np, math
mp.dps=60
def h(N,K,t):
    s=mpf(0)
    for j in range(0,t+1):
        if j<=K and t-j<=N-K: s+=(-1)**j*B(K,j)*B(N-K,t-j)
    return s/B(N,t)
def star_delta(n,k,m,t):
    M=B(n,2); K2=k*(k-1)//2; v=t+1; tot=mpf(0)
    for c in (0,1):
        for r in range(0,t+1):
            w=c+r
            if w>k: continue
            pw=B(t,r)*B(n-v,k-w)/B(n,k); a=r if c else 0
            tot+=pw*(-1)**a*h(int(M)-K2,m-K2,t-a)
    return tot-h(int(M),m,t)
for n,dl in [(10**4,0.3),(10**4,0.45),(10**6,0.3)]:
    k=round(n**dl); M=n*(n-1)//2; m=round(math.exp(-2)*M)
    vals=[(t,float(star_delta(n,k,m,t))) for t in [2,4,8,16,32]]
    print(f"n={n} k={k} (delta={dl}): "+", ".join(f"t={t}:{d:+.2e}" for t,d in vals))
# Monte Carlo: parity of sum_v bit_j(d_v) (GF(2) degree 2^j) on the slice
rng=np.random.default_rng(1456)
def sample(n,m,k,pl):
    iu=np.triu_indices(n,1); Mm=len(iu[0])
    if pl:
        K=rng.choice(n,k,replace=False); S=np.zeros(n,bool); S[K]=True
        inK=S[iu[0]]&S[iu[1]]; a=np.nonzero(inK)[0]; b=np.nonzero(~inK)[0]
        ch=np.concatenate([a,rng.choice(b,m-len(a),replace=False)])
    else: ch=rng.choice(Mm,m,replace=False)
    d=np.bincount(iu[0][ch],minlength=n)+np.bincount(iu[1][ch],minlength=n); return d
n=300; k=round(n**0.45); M=n*(n-1)//2; m=round(math.exp(-2)*M); T=3000
DX=[sample(n,m,k,False) for _ in range(T)]; DY=[sample(n,m,k,True) for _ in range(T)]
for j in range(0,6):
    fx=np.mean([ (np.sum((d>>j)&1))%2 for d in DX]); fy=np.mean([(np.sum((d>>j)&1))%2 for d in DY])
    print(f"n={n} k={k}: parity of sum_v bit_{j}(d_v) (GF(2) degree {2**j}): P_X={fx:.3f} P_Y={fy:.3f} adv={abs(fy-fx):.3f} (MC sd ~ {math.sqrt(0.5/T):.3f})")
mx=np.array([d.max() for d in DX]); my=np.array([d.max() for d in DY]); t=np.median(mx)
print(f"max-degree test (not low GF(2) degree): adv={abs(np.mean(my>=t)-np.mean(mx>=t)):.3f}")
