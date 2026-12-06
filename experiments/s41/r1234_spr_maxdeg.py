# Round 1234: (SPR) in marginal form for the max-degree threshold at one density p (independence approximation).
# P1 = Pr[max deg(W + E(K)) >= th], W ~ G(n, p'), p' matched; P2(dN) = Pr[max deg >= th] under G(n, p + dN/N) (W plus the
# same number of random pairs plus dN extra pairs). Defect(dN) = max_th (P1 - P2(dN)). RDOM bound on the mixture
# advantage of this test family: N * (dN/(Delta N) + defect) = dN/Delta + N * defect; minimise over dN.
import numpy as np, math
from scipy.stats import binom
out=[]; p=0.55; Dl=0.1
for n in (200,1000,5000,20000,100000):
    N=n*(n-1)//2; k=math.ceil(2*math.log(n)/math.log(1/0.6))+2; a=k*(k-1)//2
    pp=(N*p-a)/(N-a)
    sig=math.sqrt(n*p*(1-p)); ths=np.arange(int(n*p),int(n*p+7*sig))
    l1=(n-k)*binom.logcdf(ths-1,n-1,pp)+k*binom.logcdf(ths-k,n-k,pp)
    best=None; rows=[]
    for dN in [0,1,3,10,30,100,300,1000,3000,10000,30000]:
        q=p+dN/N
        l2=n*binom.logcdf(ths-1,n-1,q)
        defect=max(0.0,float(np.max(np.exp(l2)-np.exp(l1))))   # P1 - P2 = cdf2 - cdf1
        tot=dN/Dl+N*defect
        rows.append((dN,N*defect,tot))
        if best is None or tot<best[2]: best=(dN,N*defect,tot)
    line=f"n={n} k={k}: N*defect at dN=0: {rows[0][1]:.4g}; best RDOM total N*(delta/Delta+defect) = {best[2]:.4g} at dN={best[0]} (N*defect there {best[1]:.4g}); rows "+", ".join(f"{d}:{x:.3g}" for d,x,_ in rows)
    out.append(line); print(line,flush=True)
open('experiments/s41/r1234_out.txt','w').write("\n".join(out)+"\n")
