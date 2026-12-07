# Consistency check of C1306: advantage of the max-degree test [maxdeg >= d] between the density mixture (p ~ U[p0, p0+Delta])
# and the planted law (p' density-matched, planted K_k), in the independent-degree approximation:
#   null:    Pr[max >= d] = 1 - E_p[ F_p(d-1)^n ],  F_p the Bin(n-1, p) CDF;
#   planted: k planted vertices have degree Bin(n-k, p') + (k - 1), others Bin(n-1, p'), p' = p - C(k,2)(1-p)/N (matching expected edges).
# Report max_d N * |advantage| and compare with polylog (log n)^3.
import numpy as np
from scipy.stats import binom
for n in [1000,4000,16000]:
    N=n*(n-1)/2; k=int(2*np.log2(n))+2; p0=0.5; Delta=0.1
    ps=np.linspace(p0,p0+Delta,201)
    lo=int(n*p0); hi=int(n*(p0+Delta))+int(6*np.sqrt(n))
    ds=np.arange(lo,hi,max(1,(hi-lo)//400))
    best=0; bd=None
    for d in ds:
        a0=[];a1=[]
        for p in ps:
            pp=p-(k*(k-1)/2)*(1-p)/N
            a0.append(1-binom.cdf(d-1,n-1,p)**n)
            Fo=binom.cdf(d-1,n-1,pp); Fk=binom.cdf(d-1-(k-1),n-k,pp)
            a1.append(1-Fo**(n-k)*Fk**k)
        adv=abs(np.mean(a1)-np.mean(a0))
        if adv>best: best=adv; bd=d
    print(f"n={n} k={k}: max_d N*|adv| = {N*best:.4g} at d={bd}  (log n)^3 = {np.log(n)**3:.4g}  ratio = {N*best/np.log(n)**3:.3g}")
