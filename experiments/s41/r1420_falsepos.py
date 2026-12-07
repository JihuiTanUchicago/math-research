# Round 1420: relative-advantage bound of an OR of l-cliques (approximator) at threshold density,
# rho(l) = sum_(a=2..l) C(l,a) [k]_a/[n]_a p^(-C(a,2))  (MIX/PIV per unit mu, R439), in log10,
# for n = 2^64, 2^256, 2^1024, k = ln n, l = k/2 (and l = k/4, 3k/4); largest term and its a.
from mpmath import mp, mpf, log, binomial, exp, log10
mp.dps=60
def lff(x,a):  # log of falling factorial
    s=mpf(0)
    for i in range(a): s+=log(mpf(x)-i)
    return s
def run(bits,frac):
    n=mpf(2)**bits; k=int(round(float(log(n)))); l=max(2,int(round(k*frac)))
    lp=-(lff(n,k)-lff(k,k))/ (k*(k-1)/2)   # log p from C(n,k) p^C(k,2) = 1
    terms=[]
    for a in range(2,l+1):
        t=log(binomial(l,a))+lff(k,a)-lff(n,a)-lp*a*(a-1)/2
        terms.append((t,a))
    tot=max(terms)[0]+log(sum(exp(t-max(terms)[0]) for t,_ in terms))
    tm,am=max(terms)
    return k,l,float(lp/log(10)),float(tot/log(10)),am,float(tm/log(10)),float(terms[0][0]/log(10))
print("bits k l log10 p log10 rho(l) argmax_a log10 max-term log10 pair-term")
for bits in (64,256,1024):
    for frac in (0.25,0.5,0.75):
        print(bits,*[round(x,3) if isinstance(x,float) else x for x in run(bits,frac)])
