# Profile a(i) = E m(W + E(V_i)) for nested planted sets V_0 < V_1 < ... < V_k (|V_i| = i), and the signed tail
#   E Tail_{v0} = sum_i beta_i a(i) = sum_{u >= v0} C(k, u) (Delta^u a)(0),  beta_k = 1, beta_i = C(k,i)(-1)^(v0-i) C(k-i-1, v0-i-1) (i < v0).
# m = [S >= theta], theta averaged uniformly over a window of one null s.d. around the median (smooth threshold law).
import numpy as np, sys, math, time
n=int(sys.argv[1]); S=int(sys.argv[2]); seed=int(sys.argv[3]); k=int(sys.argv[4]); v0=int(sys.argv[5])
rng=np.random.default_rng(seed); p=0.5
def G():
    U=np.triu(rng.random((n,n))<p,1); return (U|U.T).astype(np.int32)
def stats(A):
    deg=A.sum(1); A2=A@A; np.fill_diagonal(A2,0); tri=(A2*A).sum(1)//2
    return {'a_cnt_deg':int((deg>=dthr).sum()),'b_maxcodeg':int(A2.max()),'c_maxtri':int(tri.max()),
            'd_top_nbrs':int(A[:,deg>=dtop].sum(1).max()),'e_edges':int(deg.sum()//2)}
pil=[G() for _ in range(20)]; degs=np.concatenate([a.sum(1) for a in pil])
dthr=int(np.quantile(degs,0.95)); dtop=int(np.quantile(degs,1-1/math.sqrt(n)))
null=[stats(a) for a in pil]; keys=list(null[0])
med={q:np.median([s[q] for s in null]) for q in keys}; w={q:max(2.0,float(np.std([s[q] for s in null]))) for q in keys}
def smooth_ind(q,x):   # average over theta uniform in [med - w/2, med + w/2] of [x >= theta]
    lo=med[q]-w[q]/2; return min(1.0,max(0.0,(x-lo)/w[q]))
beta=np.zeros(k+1); beta[k]=1
for i in range(v0): beta[i]=math.comb(k,i)*(-1)**(v0-i)*math.comb(k-i-1,v0-i-1)
prof={q:np.zeros((S,k+1)) for q in keys}; t0=time.time()
for s in range(S):
    A=G(); order=rng.permutation(n)[:k]; B=A.copy()
    for i in range(k+1):
        if i>=2:
            x=order[i-1]; B[x,order[:i-1]]=1; B[order[:i-1],x]=1
        st=stats(B)
        for q in keys: prof[q][s,i]=smooth_ind(q,st[q])
print(f"n={n} S={S} k={k} v0={v0} time={time.time()-t0:.0f}s; N={n*(n-1)//2}")
for q in keys:
    P=prof[q]; a=P.mean(0); T=P@beta; Tm=T.mean(); Tse=T.std()/math.sqrt(S)
    diffs=[sum((-1)**(u-i)*math.comb(u,i)*a[i] for i in range(u+1)) for u in range(k+1)]
    # degree-(v0-1) polynomial fit residual of a(i)
    co=np.polyfit(np.arange(k+1),a,v0-1); res=np.abs(np.polyval(co,np.arange(k+1))-a).max()
    print(f"  {q}: a(0)={a[0]:.4f} a(k)={a[k]:.4f} adv={a[k]-a[0]:.4f}  E Tail={Tm:.3e} (se {Tse:.1e}, {abs(Tm)/Tse:.1f} se)  E|Tail|={np.abs(T).mean():.3e}  max poly-fit residual={res:.1e}")
    print(f"      Delta^u a(0), u=1..6: "+" ".join(f"{d:.1e}" for d in diffs[1:7]))
