# Round 1421: conditional Razborov-type bound S >= (adv/2) / (L^2 [k]_(l+1)/[n]_(l+1)) at threshold density,
# with L = (P-1)^l l! (Erdos-Rado sunflower bound, P petals), k = ln n, l = k/2; reported as log2 S and as a power of n.
from mpmath import mp, mpf, log, factorial
mp.dps=50
def lff(x,a):
    s=mpf(0)
    for i in range(a): s+=log(mpf(x)-i)
    return s
print("bits k l petals log2 L log2 kappa_large log2 S_lower S_lower as n^x")
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); l=k//2
    for P in (2, int(round(float(log(n)))) , k):
        logL=l*log(P-1)+log(factorial(l)) if P>2 else log(factorial(l))
        lk=2*logL+lff(k,l+1)-lff(n,l+1)
        lS=log(mpf(0.5))-lk
        print(bits,k,l,P,round(float(logL/log(2)),1),round(float(lk/log(2)),1),round(float(lS/log(2)),1),round(float(lS/log(n)),2))
