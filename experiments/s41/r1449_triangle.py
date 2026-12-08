# Round 1449: per-gate advantage of the triangle-count threshold gate on the slice G(n,m), planted k-clique.
import numpy as np, math
rng=np.random.default_rng(1449)
def sample(n,m,k,planted):
    iu=np.triu_indices(n,1); M=len(iu[0])
    A=np.zeros((n,n),dtype=np.int64)
    if planted:
        K=rng.choice(n,k,replace=False); Kset=np.zeros(n,bool); Kset[K]=True
        inK=Kset[iu[0]]&Kset[iu[1]]; idx_in=np.nonzero(inK)[0]; idx_out=np.nonzero(~inK)[0]
        chosen=np.concatenate([idx_in, rng.choice(idx_out,m-len(idx_in),replace=False)])
    else:
        chosen=rng.choice(M,m,replace=False)
    A[iu[0][chosen],iu[1][chosen]]=1; A=A+A.T
    return int(np.trace(A@A@A))//6
def run(n,k,p,T):
    M=n*(n-1)//2; m=round(p*M)
    X=np.array([sample(n,m,k,False) for _ in range(T)]); Y=np.array([sample(n,m,k,True) for _ in range(T)])
    sig=math.comb(k,3)*(1-p**3); sd=X.std()
    best=max(abs((Y>=t).mean()-(X>=t).mean()) for t in np.unique(X))
    print(f"n={n} k={k} m={m}: mean shift={Y.mean()-X.mean():.2f} (pred {sig:.2f}), null sd={sd:.2f}, delta=shift/sd={sig/sd:.4f}, best threshold advantage={best:.4f}")
run(40,4,math.exp(-2),4000); run(60,4,math.exp(-2),3000); run(60,6,math.exp(-2),3000)
# asymptotics at k = ln n, p = e^-2: slice variance of triangle count ~ C(n,3) p^3 (1-p^3) minus edge-count part (removed);
p=math.exp(-2)
for n in [10**3,10**6,10**12]:
    k=round(math.log(n)); sig=math.comb(k,3)*(1-p**3)
    var=math.comb(n,3)*p**3*(1-p**3)    # upper estimate of slice variance
    d=sig/math.sqrt(var)
    print(f"n={n} k={k}: delta >= {d:.3e}  ~ n^{math.log(d)/math.log(n):.3f}  (per-gate advantage of order delta)")
