# Round 1468: p-biased van der Corput identity for cubic GF(2) forms:
#   E_p[(-1)^C]^2 = E_h E_{x ~ mu_h}[(-1)^(C(x) + C(x+h))],  h_i iid Bernoulli(2p(1-p)),
#   mu_h: x_i uniform where h_i = 1, x_i ~ Bernoulli(p^2/(p^2+(1-p)^2)) where h_i = 0.  Exact check on N = 10.
import numpy as np, itertools, math
rng=np.random.default_rng(1468)
N=10; p=math.exp(-2)
X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int64)
def evalC(mons,x): return sum(np.prod(x[:,list(m)],axis=1) for m in mons)%2
def meas(pv): w=np.prod(np.where(X==1,pv,1-pv),axis=1); return w
for t in range(5):
    mons=[tuple(sorted(rng.choice(N,3,replace=False))) for _ in range(rng.integers(5,25))]+[tuple(sorted(rng.choice(N,2,replace=False))) for _ in range(rng.integers(0,8))]
    c=evalC(mons,X); lhs=float(np.dot(meas(np.full(N,p)),1-2*c))**2
    ph=2*p*(1-p); pt=p*p/(p*p+(1-p)**2); rhs=0.0; rhs_abs=0.0
    for hm in range(1<<N):
        h=X[hm]; wh=float(np.prod(np.where(h==1,ph,1-ph)))
        mu=meas(np.where(h==1,0.5,pt)); xh=X^h; ch=evalC(mons,xh)
        val=float(np.dot(mu,1-2*((c+ch)%2))); rhs+=wh*val; rhs_abs+=wh*abs(val)
    print(f"form {t}: {len(mons)} monomials: E_p[(-1)^C]^2 = {lhs:.6f}, identity RHS = {rhs:.6f}, bound E_h|...| = {rhs_abs:.6f}")
