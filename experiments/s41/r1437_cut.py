# Round 1437: mixed drop3 gates of size s (OR over a random family of F_s s-sets of the clique indicator):
# mu = F_s p^C(s,2) (present terms in X), eps = P[gate off in X] ~ exp(-mu) (Poisson, weak overlap),
# coverage = expected number of family s-sets inside a random k-set = F_s C(k,s)/C(n,s).
from math import comb, exp
print("n k s F mu eps=P[off in X] coverage(E # family sets inside K)")
for n,k in [(24,5),(32,5),(32,6)]:
    p=comb(n,k)**(-1/comb(k,2))
    for s in (3,4):
        for F,lab in [(1,'1'),(n,'n'),(n*n,'n^2'),(comb(n,s),'all')]:
            F=min(F,comb(n,s)); mu=F*p**comb(s,2); cov=F*comb(k,s)/comb(n,s)
            print(n,k,s,lab,f"{mu:.3g}",f"{exp(-mu):.3g}",f"{cov:.3g}")
# Part 2: max over u in [s, 2s] of log10 N*_u for s = k/4 (counting bound S >= adv beta/(c (1+D) max N*_u)).
from mpmath import mp, mpf, log
mp.dps=40
def lff(x,a):
    r=mpf(0)
    for i in range(a): r+=log(mpf(x)-i)
    return r
print("bits k s=k/4 log10 max_{u in [s,2s]} N*_u  -> log10 S-bound (adv beta/(c(1+D)) = 1)  as power of n")
for bits in (64,256,1024):
    n=mpf(2)**bits; k=int(round(float(log(n)))); M=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/M; s=k//4
    vals=[(lff(k,u)-lff(n,u)-lp*(u*(u-1)//2))/log(10) for u in range(s,2*s+1)]
    m=max(vals)
    print(bits,k,s,round(float(m),2),round(float(-m),2),round(float(-m*log(10)/log(n)),2))
