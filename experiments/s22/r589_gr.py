# 3-uniform 3-partite H, T_H = sum_{(u,v,w) in H} x_u y_v z_w (no private index). GR estimate via |Z(F_p)|, Z = {(x,y): for each w, sum_{(u,v,w)} x_u y_v = 0}
import itertools, random, math, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def vc3(H,n):
    keys=[(i,v) for i in range(3) for v in range(n)]; A=np.zeros((len(H),len(keys)))
    for r,e in enumerate(H):
        for i in range(3): A[r,keys.index((i,e[i]))]=1
    return round(milp(np.ones(len(keys)),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(keys)),bounds=Bounds(0,1)).fun)
def antichain(H):
    return not any(a!=b and all(a[i]<=b[i] for i in range(3)) for a in H for b in H)
def grest(H,n,p):
    X=np.array(list(itertools.product(range(p),repeat=n)))  # p^n
    cnt=0
    for y in itertools.product(range(p),repeat=n):
        ok=np.ones(len(X),bool)
        for w in range(n):
            s=np.zeros(len(X),int)
            for (u,v,ww) in H:
                if ww==w: s=s+X[:,u]*y[v]
            ok&=(s%p==0)
        cnt+=ok.sum()
    return 2*n-math.log(cnt,p)
rng=random.Random(3); n=3
for t in range(14):
    H=sorted({(rng.randrange(n),rng.randrange(n),rng.randrange(n)) for _ in range(rng.randint(4,8))})
    v=vc3(H,n); print(f"|H|={len(H)} antichain={antichain(H)} VC={v} GR~(p=11)={grest(H,n,11):.2f} GR~(p=13)={grest(H,n,13):.2f}",flush=True)
