# OR of M subset clique events: m = OR_j [S_j contains K_r], |S_j| = t uniform. Poisson model:
#   Lambda(i) = M E_rr[ sum_j C(rr, j) C(t - rr, r - j) p^(C(r,2) - C(j,2)) ],  rr ~ Hypergeom(n, t, i),
# a(i) = 1 - exp(-Lambda(i)); M = ln 2 / (C(t, r) p^C(r,2)) (constant probability), r the largest value with M <= n^2.
# Circuit size about M C(t, r) (polynomial only when t^r is: r = O(log n / log t)). Ratio N|err|/(1+I), I = d a(0)/dp.
import mpmath as mp, math
mp.mp.dps=60
def hyp(n,t,i,r): return mp.binomial(t,r)*mp.binomial(n-t,i-r)/mp.binomial(n,i)
def newton(a,k,v0):
    return a[k]-sum(a[i]*mp.fprod([mp.mpf(k-j)/(i-j) for j in range(v0) if j!=i]) for i in range(v0))
for n in [200,1000,5000]:
    N=n*(n-1)//2; k=int(round(2*math.log(n))); L=math.log(n)
    for t in sorted(set([int(round(L)),int(round(2*L)),int(round(4*L)),int(round(n**(1/3))),int(round(n**0.5))])):
        p0=mp.mpf(1)/2; r=2
        while r+1<=t and mp.log(2)/(mp.binomial(t,r+1)*p0**mp.binomial(r+1,2))<=n*n: r+=1
        M=mp.log(2)/(mp.binomial(t,r)*p0**mp.binomial(r,2))
        if M<1: continue
        size=M*mp.binomial(t,r)
        def Lam(i,p):
            return M*sum(hyp(n,t,i,rr)*sum(mp.binomial(rr,j)*mp.binomial(t-rr,r-j)*p**(mp.binomial(r,2)-mp.binomial(j,2)) for j in range(0,min(rr,r)+1)) for rr in range(0,min(i,t)+1))
        a=[-mp.expm1(-Lam(i,p0)) for i in range(k+1)]
        h=mp.mpf(10)**-15; I=(-mp.expm1(-Lam(0,p0+h))+mp.expm1(-Lam(0,p0-h)))/(2*h)
        rat=[mp.nstr(abs(newton(a,k,v0))*N/(1+I),3) for v0 in [5,7]]
        print(f"n={n} k={k} t={t} r={r} M={mp.nstr(M,3)} size~{mp.nstr(size,3)}: a(0)={mp.nstr(a[0],3)} a(k)-a(0)={mp.nstr(a[k]-a[0],3)} I={mp.nstr(I,3)}  N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]}",flush=True)
