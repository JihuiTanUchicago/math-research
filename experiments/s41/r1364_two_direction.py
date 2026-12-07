# Both directions enter PREC (alternating slice sum). Hybrid Y_d, d = d*(1 - delta): eps(delta) = max(positive floor, negative floor),
# positive floor = edge-count advantage (h = n), negative floor = most negative min-degree statistic (degrees independent).
import math, mpmath as mp
from scipy.stats import binom
import importlib.util, sys
spec=importlib.util.spec_from_file_location("s","experiments/s41/r1363_hybrid_signs.py")
src=open("experiments/s41/r1363_hybrid_signs.py").read().split("for n in [200,800,10**4]")[0]
exec(src)
def negfloor(n,k,p,d):
    best=0
    for th in range(int(0.3*n),int(0.7*n)):
        qx=binom.sf(th-1,n-1,p); qy0=binom.sf(th-1,n-1,p-d); qyk=binom.sf(th-1-(k-1),n-k,p-d)
        a=math.exp((n-k)*math.log(max(qy0,1e-300))+k*math.log(max(qyk,1e-300)))-math.exp(n*math.log(max(qx,1e-300)))
        best=min(best,a)
    return -best
print("n k delta pos neg eps ceiling=log2(1/eps)-1")
for n in [200,400,800]:
    k=int(2*math.log2(n))+2; p=0.5; Nn=n*(n-1)/2; ds=math.comb(k,2)*(1-p)/Nn
    for delta in [1.0,0.5,n**-0.5,0.0]:
        d=ds*(1-delta); pos=float(edge_adv(n,k,p,d,n)); neg=negfloor(n,k,p,d) if d>0 else 0.0
        eps=max(pos,neg,1e-300)
        print(n,k,f"{delta:.3f}",f"{pos:.2e}",f"{neg:.2e}",f"{eps:.2e}",f"{math.log2(1/eps)-1:.2f}")
