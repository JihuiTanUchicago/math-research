# Round 1439: spread needed for the Janson factor. For an R-spread family of u-sets (at most R^(-|C|) |F| members
# contain any set C), Delta/mu <= mu * sum_(j=2..u-1) C(u,j) R^(-j) p^(-C(j,2)), so
# P[off in X] <= (1 + Delta/mu)/mu <= 1/mu + Sigma(R), Sigma(R) = sum_j C(u,j) R^(-j) p^(-C(j,2)).
# R*(u) = least R with Sigma(R) <= 1/2 (bisection in log scale). Compare with the maximal spread about n/u.
from mpmath import mp, mpf, log, binomial, exp
mp.dps=50
def lff(x,a):
    r=mpf(0)
    for i in range(a): r+=log(mpf(x)-i)
    return r
def Sigma(lR,u,lp):
    s=mpf(0)
    for j in range(2,u):
        s+=exp(log(binomial(u,j))-j*lR-lp*(j*(j-1)//2))
    return s
print("bits k u log_n R*(u)  log_n (n/u)  feasible?")
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/M
    for u in (k//4,k//2):
        lo,hi=mpf(0),log(n)*3
        for _ in range(200):
            mid=(lo+hi)/2
            if Sigma(mid,u,lp)>0.5: lo=mid
            else: hi=mid
        print(bits,k,u,round(float(hi/log(n)),3),round(float(log(n/u)/log(n)),3),"yes" if hi<log(n/u) else "no")
