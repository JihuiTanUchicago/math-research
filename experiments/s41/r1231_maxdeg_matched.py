# Round 1231: advantage of max-degree and max-codegree thresholds between X = G(n, p) and the density-matched
# Y = G(n, p') + K_k, p' = (N p - C(k,2)) / (N - C(k,2)), p ~ U[p0, p0 + Delta]; N = C(n,2) variables.
# Independence approximation: degrees (codegrees) treated as independent binomials (calibration only; correlations of
# degrees in G(n, p) are O(1/n) and may matter at the 1/N scale).
#   max degree: P[max < th] = F(n-1, p; th-1)^n under X; under Y: F(n-1, p'; th-1)^(n-k) * F(n-k, p'; th-k)^k.
#   max codegree: pairs N; codeg ~ Bin(n-2, q^2); under Y the C(k,2) planted pairs have (k-2) + Bin(n-k, p'^2), pairs with
#   one endpoint in K: Bin(n-2, p'^2) approximately (common neighbours in K have probability p' for one side, 1 for the other:
#   (k-1) of the n-2 candidates have probability p' instead of p'^2), modelled as Bin(k-1, p') + Bin(n-k-1, p'^2).
# Report: max over th of N * (mixture-averaged advantage), and the same with an undamped (fixed p) model.
import numpy as np, math
from scipy.stats import binom
out=[]
p0,Dl=0.5,0.1
def mixture_adv(n,k,stat,grid=41):
    N=n*(n-1)//2; a=k*(k-1)//2
    ps=np.linspace(p0,p0+Dl,grid)
    best=(0,None)
    # candidate thresholds around the typical max
    if stat=='deg':
        lo=int((n-1)*p0); hi=int((n-1)*(p0+Dl)+6*math.sqrt(n))
    else:
        lo=int((n-2)*p0**2); hi=int((n-2)*(p0+Dl)**2+8*math.sqrt(n))
    ths=np.arange(lo,hi+1,max(1,(hi-lo)//400))
    adv=np.zeros(len(ths))
    for p in ps:
        pp=(N*p-a)/(N-a)
        if stat=='deg':
            lx=n*binom.logcdf(ths-1,n-1,p)
            ly=(n-k)*binom.logcdf(ths-1,n-1,pp)+k*binom.logcdf(ths-k,n-k,pp)
        else:
            lx=N*binom.logcdf(ths-1,n-2,p*p)
            # planted pairs: (k-2) + Bin(n-k, pp^2); one-endpoint pairs (k (n-k) of them): Bin(k-1,pp)+Bin(n-k-1,pp^2) ~ approx by
            # normal-free convolution: use mean shift approximation Bin(n-2, pp^2) shifted by (k-1)(pp - pp^2) rounded
            sh=int(round((k-1)*(pp-pp*pp)))
            ly=(N-a-k*(n-k))*binom.logcdf(ths-1,n-2,pp*pp)+a*binom.logcdf(ths-1-(k-2),n-k,pp*pp)+k*(n-k)*binom.logcdf(ths-1-sh,n-2,pp*pp)
        adv+=np.exp(lx)-np.exp(ly)
    adv/=len(ps)
    i=np.argmax(np.abs(adv))
    return N*adv[i],ths[i],N
for n in (200,1000,5000,20000,100000):
    k=math.ceil(2*math.log(n)/math.log(1/(p0+Dl)))+2
    r1=mixture_adv(n,k,'deg')
    line=f"n={n} N={r1[2]} k={k}: max-degree threshold: N*adv={r1[0]:.4g} at th={r1[1]}"
    if n<=5000:
        r2=mixture_adv(n,k,'cod',grid=21); line+=f"; max-codegree threshold: N*adv={r2[0]:.4g} at th={r2[1]}"
    out.append(line); print(line,flush=True)
open('experiments/s41/r1231_out.txt','w').write("\n".join(out)+"\n")
