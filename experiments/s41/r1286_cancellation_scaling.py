# (A) Exact cancellation factor for the single-critical-vertex tail of the max-degree threshold:
#   rho(n) = |E_{m,r} A(m, r, s)| / E_{m,r} |A(m, r, s)|, r = d - deg(x), deg(x) ~ Bin(n-1, 1/2) conditioned on d - m <= deg < d
#   (x critical with m absent K-neighbours), m ~ Bin(k-1, 1/2), k ~ Poisson(kappa), kappa = ln n, d with n P[deg >= d] = 1, s = v0 - 1.
# (B) Lemma CSV-k check: for f = OR_{x in C} [x in U][|U cap Abar_x| >= r_x], sum over all threshold vectors r in prod [1, m_x]
#   of the U-expansion tail vanishes when v0 > 2|C| (brute force, random small instances, overlapping Abar sets allowed).
from math import comb, lgamma, log, exp, sqrt
import itertools, random
def A(m,r,s): return sum(comb(m,j)*(-1)**(j-r)*comb(j-1,r-1) for j in range(max(s,r),m+1))
def lbin(N,k): return lgamma(N+1)-lgamma(k+1)-lgamma(N-k+1)-N*log(2)
def pois(l,k): return exp(-l+k*log(l)-lgamma(k+1))
print("(A)")
for n in [10**3,10**4,10**5,10**6]:
    kappa=log(n); N1=n-1
    # d: smallest with n*P[Bin >= d] <= 1
    tail=0.0; d=N1
    while True:
        t=exp(lbin(N1,d)); 
        if n*(tail+t)>1: break
        tail+=t; d-=1
    d+=1
    for v0 in [5,7]:
        s=v0-1; num=0.0; den=0.0
        for k in range(1,60):
            pk=pois(kappa,k)
            if pk<1e-14: continue
            for m in range(0,k):
                pm=comb(k-1,m)/2**(k-1)
                for r in range(1,m+1):
                    w=exp(lbin(N1,d-r)); a=A(m,r,s)
                    num+=pk*pm*w*a; den+=pk*pm*w*abs(a)
        print(f"n={n} kappa={kappa:.2f} d={d} v0={v0}: rho={abs(num)/den:.4g}  kappa*sqrt(log n/n)={kappa*sqrt(log(n)/n):.4g}")
print("(B)")
rng=random.Random(1286); bad=0; tested=0
for trial in range(60):
    k=rng.randint(4,7); K=list(range(k)); c=rng.randint(1,2); C=rng.sample(K,c)
    Ab={x:set(y for y in K if y!=x and rng.random()<0.6) for x in C}
    ranges=[range(1,len(Ab[x])+1) for x in C]
    if any(len(r)==0 for r in ranges): continue
    subsets=[frozenset(U) for t in range(k+1) for U in itertools.combinations(K,t)]
    for v0 in range(2*c+1,k+1):
        total=0
        for rv in itertools.product(*ranges):
            f={U:int(any(x in U and len(Ab[x]&U)>=rr for x,rr in zip(C,rv))) for U in subsets}
            for U in subsets:
                if len(U)>=v0:
                    total+=sum((-1)**(len(U)-len(V))*f[frozenset(V)] for t in range(len(U)+1) for V in itertools.combinations(sorted(U),t))
        tested+=1
        if total!=0: bad+=1
print("(B) instances",tested,"nonzero totals",bad)
print("(C) identity sum_r lam^(r-1) A(m,r,s) = sum_{j>=s} C(m,j)(lam-1)^(j-1):")
from fractions import Fraction
ok=True
for m in range(0,16):
  for s in range(2,10):
    for lam in [Fraction(3,2),Fraction(7,5),Fraction(-2,3),Fraction(5)]:
      lhs=sum(lam**(r-1)*A(m,r,s) for r in range(1,m+1)); rhs=sum(comb(m,j)*(lam-1)**(j-1) for j in range(s,m+1))
      ok&=(lhs==rhs)
print("(C) exact rational check m<16, 2<=s<10, four lambdas:",ok)
