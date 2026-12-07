# Calibration of the coupling d a-bar/di ~ (i-1)(1-p) I / N (planting vertex i adds (i-1)(1-p) absent star edges; random edges would
# give exactly this first-order change). Ratio rho(i) = (a(i) - a(i-1)) / ((i-1)(1-p) I / N) for max degree (Poisson model of R376)
# and for the edge-count threshold (exact: rho = 1 to first order).
import mpmath as mp, math
mp.mp.dps=50
def q(N,d,p):
    if d<=0: return mp.mpf(1)
    t=mp.binomial(N,d)*p**d*(1-p)**(N-d); tot=mp.mpf(0); j=d
    while j<=N and t>tot*mp.mpf(10)**-60:
        tot+=t; t=t*(N-j)/(j+1)*p/(1-p); j+=1
    return tot
for n in [10**3,10**4,10**5]:
    p=mp.mpf(1)/2; N=n*(n-1)//2; k=int(round(2*math.log(n)))
    lo,hi=n//2,n-1
    while hi-lo>1:
        mid=(lo+hi)//2
        if 1-mp.exp(-n*q(n-1,mid,p))>0.5: lo=mid
        else: hi=mid
    d=hi
    prof=lambda i,pp: 1-mp.exp(-((n-i)*q(n-1,d,pp)+i*q(n-i,d-(i-1),pp)))
    h=mp.mpf(10)**-12; I=(prof(0,p+h)-prof(0,p-h))/(2*h)
    a=[prof(i,p) for i in range(k+1)]
    rho=[(a[i]-a[i-1])/((i-1)*(1-p)*I/N) for i in range(2,k+1)]
    print(f"max-degree n={n} k={k}: rho(i), i=2..k: "+" ".join(mp.nstr(r,3) for r in rho))
