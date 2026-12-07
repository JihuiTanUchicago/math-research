# Hybrid planted laws Y_d = G(n, p - d) + K_k versus X = G(n, p). Edge-count statistic: signed advantage about
#   phi(0) * (C(k,2)(1-p) - d N) / sd,  sd = sqrt(N p (1-p)).
# d = 0: dominated (only positive side, floor k^2/n); d = d* = C(k,2)(1-p)/N: matched (edge advantage 0, two-sided needed).
# The negation ceiling from the edge count alone: t <= log2(1 / |edge advantage|) - 1 (PREC/PREC1 with eta -> 0).
import math
for n in [10**6,10**9]:
    N=n*(n-1)/2; p=0.5; k=int(2*math.log2(n))+2; sd=math.sqrt(N*p*(1-p)); phi=1/math.sqrt(2*math.pi)
    dstar=math.comb(k,2)*(1-p)/N
    print(f"n={n:.0e} k={k} p={p}: matched d*={dstar:.3e}; log2 N={math.log2(N):.1f}")
    for frac in [0.0,0.5,0.9,0.99,0.999,1.0]:
        d=frac*dstar
        adv=phi*(math.comb(k,2)*(1-p)-d*N)/sd
        ceil=math.log2(1/abs(adv))-1 if adv!=0 else float('inf')
        side="positive side only (dominated)" if frac==0 else ("two-sided needed" if frac>0 else "")
        print(f"   d = {frac} d*: edge advantage {adv:.3e}, negation ceiling from edge count t <= {ceil:.1f}; {side}")
