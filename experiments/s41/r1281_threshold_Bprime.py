# F187: (*') against the edge-count threshold g = [|W| >= theta], theta = round(N p0).
# Lower bound Pr[B'_{v0}(g)] >= Pr[|W| = theta - 1] * Pr[union of absent pairs inside K >= v0] (computed with |K| ~ Bin(n, kappa/n)).
# Allowance: (6 max(1,kappa))^(-2 v0) (tau (1 + Delta I(g)) / (2N))^2 with I(g) <= sqrt(2N/pi)/(...) upper bounded by C sqrt(N), C = 1/sqrt(p0 (1-p0)).
from math import lgamma, log, exp, sqrt, comb
def binpmf(N,p,k): return exp(lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1)+k*log(p)+(N-k)*log(1-p))
for n in [10**3,10**4,10**5]:
    N=n*(n-1)//2; p0=0.5; Delta=0.1; tau=1.0; kappa=log(n); v0=8
    th=round(N*p0)
    fixed=binpmf(N,p0,th-1)
    # density mixture p ~ U[p0, p0+Delta]: average pmf over a grid
    # threshold at the centre of the mixture window: (1/Delta) int pmf dp = 1/(Delta (N+1)) up to exponentially small edge terms
    mix=1.0/(Delta*(N+1))
    # Pr[|K| >= v0] as a proxy for the union condition (absent pairs inside K touch almost all of K at p' = 1/2 when |K| >= v0+2)
    a=kappa/n; pK=1-sum(comb(n,j)*a**j*(1-a)**(n-j) for j in range(v0+2))
    I=sqrt(N)/sqrt(p0*(1-p0))
    allow=(6*max(1,kappa))**(-2*v0)*(tau*(1+Delta*I)/(2*N))**2
    print(f"n={n} fixed-p lower={fixed*pK:.3e} mixture lower={mix*pK:.3e} allowance(upper)={allow:.3e} ratio_mix={mix*pK/allow:.3e}")

# First-moment form (**): E[2^v0 C(|K|, v0) 1_{B'}] <= tau (1 + Delta I)/(2N). For the threshold, B' is (essentially) contained in
# {|W| in theta - [r0]} x {K}, independent; upper bound for the mixture: (r0/(Delta(N+1))) * 2^v0 E C(|K|, v0), r0 = C(v0,2)
# (a union of minimal repairs on <= ... vertices can only matter when the deficit r <= C(|K|,2); we use the crude r0 = C(n_K,2)
# averaged: E[C(|K|,2) C(|K|, v0)] 2^v0 / (Delta (N+1))).
print("first-moment form (**), threshold, mixture model:")
for n in [10**3,10**4,10**5,10**6]:
    N=n*(n-1)//2; p0=0.5; Delta=0.1; tau=1.0; kappa=log(n); v0=3
    a=kappa/n
    EK=sum(comb(j,2)*comb(j,v0)*exp(lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+j*log(a)+(n-j)*log(1-a)) for j in range(0,200))
    lhs=(2**v0)*EK/(Delta*(N+1)); I=sqrt(N)/sqrt(p0*(1-p0))
    # use the lower Russo influence I_q >= c sqrt(N) at the centre: take I = sqrt(N) as a conservative value
    rhs=tau*(1+Delta*sqrt(N))/(2*N)
    print(f"n={n} lhs_upper={lhs:.3e} rhs={rhs:.3e} ratio={lhs/rhs:.3e}")
