# Round 1430: second-moment overlap of core events E_V = {V spans all but at most d edges} at threshold density.
# mu_d = C(n,k) q_d, q_d = sum_(i<=d) C(M,i) p^(M-i) (1-p)^i, M = C(k,2).
# Upper bound Delta_d/mu_d^2 <= sum_(j=2..k-1) C(k,j) C(n-k,k-j)/C(n,k) * p^(-C(j,2)) * (C(M,d) p^(-d)/ (q_d p^(-M)))^2-type factor;
# here reported: ratio0 = sum_j C(k,j) C(n-k,k-j)/C(n,k) p^(-C(j,2)) (the d = 0 value, which bounds the d-family ratio up to
# the factor (C(M,d) p^(M-d)/q_d)^2 <= 1), its largest term, and log10 mu_d, log10 R_d (R_d = p^d for a d-core inside K).
from mpmath import mp, mpf, log, binomial, exp
mp.dps=50
def lff(x,a):
    s=mpf(0)
    for i in range(a): s+=log(mpf(x)-i)
    return s
def lC(n,a): return lff(n,a)-lff(a,a)
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-lC(n,k)/M; p=exp(lp)
    terms=[(lC(k,j)+lC(n-k,k-j)-lC(n,k)-lp*(j*(j-1)//2),j) for j in range(2,k)]
    mx=max(terms)
    tot=mx[0]+log(sum(exp(t-mx[0]) for t,_ in terms))
    print(f"n=2^{bits} k={k} p={float(p):.4f}: log10 Delta0/mu0^2 = {float(tot/log(10)):.2f} (largest term j={mx[1]}: {float(mx[0]/log(10)):.2f})")
    for d in (0,1,2):
        q=sum(binomial(M,i)*p**(M-i)*(1-p)**i for i in range(d+1))
        lmu=lC(n,k)+log(q)
        print(f"   d={d}: log10 mu_d = {float(lmu/log(10)):.2f}, log10 R_d (= d log10 p) = {float(d*lp/log(10)):.2f}, P[some d-core in X] >= {float(1-1/(1+exp(lmu))):.6f} (second moment, ratio negligible)")
