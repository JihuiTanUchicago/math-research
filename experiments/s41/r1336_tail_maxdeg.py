# Low-influence monotone functions: m_d = [max degree >= d] with d deep in the tail (Pr[m_d] -> 0). Exact (mpmath) Poisson model:
#   a(i) = 1 - exp(-Lambda(i)), Lambda(i) = (n - i) q_{n-1}(d) + i q_{n-i}(d - (i - 1)),  I = d a(0)/dp (Russo).
# The clique-size profile has scale s ~ 1/lambda with lambda = log((d - mean)/(spread)) slope of the degree tail: from sqrt(n) at the
# median down to O(1) near d = n - O(1). Report N |err| / (1 + I) (the C1309 ratio at the milestone-B' allowance) for v0 = 5, 7.
import mpmath as mp, math, sys
mp.mp.dps=80
def q(N,d,p):
    if d<=0: return mp.mpf(1)
    if d>N: return mp.mpf(0)
    t=mp.binomial(N,d)*p**d*(1-p)**(N-d); tot=mp.mpf(0); j=d
    while j<=N and t>tot*mp.mpf(10)**-75:
        tot+=t; t=t*(N-j)/(j+1)*p/(1-p); j+=1
    return tot
def newton(a,k,v0):
    return a[k]-sum(a[i]*mp.fprod([mp.mpf(k-j)/(i-j) for j in range(v0) if j!=i]) for i in range(v0))
for n in [200,1000,5000]:
    p=mp.mpf(1)/2; N=n*(n-1)//2; k=int(round(2*math.log(n)))
    for frac in [0.0,0.25,0.5,0.75,0.9,0.97,1.0]:
        # d between the median of max degree (d_med) and n - 2
        lo,hi=n//2,n-1
        while hi-lo>1:
            mid=(lo+hi)//2
            if 1-mp.exp(-n*q(n-1,mid,p))>0.5: lo=mid
            else: hi=mid
        dmed=hi; d=int(round(dmed+frac*(n-2-dmed)))
        prof=lambda i,pp: -mp.expm1(-((n-i)*q(n-1,d,pp)+i*q(n-i,d-(i-1),pp)))
        a=[prof(i,p) for i in range(k+1)]
        h=mp.mpf(10)**-20; I=(prof(0,p+h)-prof(0,p-h))/(2*h)
        out=[mp.nstr(abs(newton(a,k,v0))*N/(1+I),3) for v0 in [5,7]]
        print(f"n={n} k={k} d={d} (frac {frac}): a(0)={mp.nstr(a[0],3)} a(k)={mp.nstr(a[k],3)} I={mp.nstr(I,3)}  N|err|/(1+I) v0=5,7: {out[0]}, {out[1]}")
