# OR of M rare steep events: m = OR_j [some vertex of S_j has >= d neighbours inside S_j], |S_j| = t, S_j uniform random.
# Poisson/independence model: a(i) = 1 - exp(-Lambda(i)),
#   Lambda(i) = M E_r[ (t - r) q_{t-1}(d) + r q_{t-r}(d - r + 1) ],  r = |V_i cap S_j| ~ Hypergeom(n, t, i)
# (a planted vertex of S_j gains its r - 1 planted neighbours inside S_j; non-planted vertices are unchanged).
# d is the integer making Lambda(0) closest to ln 2 (constant probability). I = d a(0)/dp. Ratio N|err|/(1+I) for v0 = 5, 7.
import mpmath as mp, math
mp.mp.dps=60
def q(N,d,p):
    if d<=0: return mp.mpf(1)
    if d>N: return mp.mpf(0)
    t=mp.binomial(N,d)*p**d*(1-p)**(N-d); tot=mp.mpf(0); j=d
    while j<=N and t>tot*mp.mpf(10)**-55:
        tot+=t; t=t*(N-j)/(j+1)*p/(1-p); j+=1
    return tot
def hyp(n,t,i,r): return mp.binomial(t,r)*mp.binomial(n-t,i-r)/mp.binomial(n,i)
def newton(a,k,v0):
    return a[k]-sum(a[i]*mp.fprod([mp.mpf(k-j)/(i-j) for j in range(v0) if j!=i]) for i in range(v0))
for n in [200,1000,5000]:
    N=n*(n-1)//2; k=int(round(2*math.log(n)))
    for t in sorted(set([int(math.ceil(2*math.log2(n))), int(round(math.sqrt(n))), n//4, n//2])):
        for M in [n, n*n]:
            p=mp.mpf(1)/2
            best=None
            for d in range(t//2, t):
                L=M*t*q(t-1,d,p)
                if best is None or abs(mp.log(L/mp.log(2)))<abs(mp.log(best[1]/mp.log(2))): best=(d,L)
                if L<mp.log(2)/50: break
            d=best[0]
            def Lam(i,pp):
                return M*sum(hyp(n,t,i,r)*((t-r)*q(t-1,d,pp)+r*q(t-r,d-r+1,pp)) for r in range(0,min(i,t)+1))
            a=[-mp.expm1(-Lam(i,p)) for i in range(k+1)]
            h=mp.mpf(10)**-15; I=(-mp.expm1(-Lam(0,p+h))+mp.expm1(-Lam(0,p-h)))/(2*h)
            rat=[mp.nstr(abs(newton(a,k,v0))*N/(1+I),3) for v0 in [5,7]]
            print(f"n={n} k={k} t={t} M={M} d={d}: a(0)={mp.nstr(a[0],3)} a(k)-a(0)={mp.nstr(a[k]-a[0],3)} I={mp.nstr(I,3)}  N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]}",flush=True)
