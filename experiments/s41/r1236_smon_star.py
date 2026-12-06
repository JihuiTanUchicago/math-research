# Round 1236: the multi-pair (union-bound) term of Lemma SMON for m = [max degree >= th] at one density p = 0.55,
# binomial planting rate kappa/n, independence approximation. RHS_multi = sum_v sum_{j>=2} Pr[deficit_v = j, m(W) = 0]
#   * C(#non-neighbours, j) (kappa/n)^(j+1) ~ n (kappa/n) Pr[m(W)=0] sum_{j>=2} Pr[deg = th - j] (kappa (1-p'))^j / j!.
# Compared with the true one-density defect (r1234 at dN = 0) and reported as N * RHS at the threshold maximising the true defect.
import numpy as np, math
from scipy.stats import binom, poisson
out=[]; p=0.55
for n in (200,1000,5000,20000,100000):
    N=n*(n-1)//2; kap=math.ceil(2*math.log(n)/math.log(1/0.6))+2; q2=(kap/n)**2
    pp=(p-q2)/(1-q2)
    sig=math.sqrt(n*p*(1-p)); ths=np.arange(int(n*p),int(n*p+7*sig))
    lam=kap*(1-pp)
    # true defect: planted vertex degree = Bin(n-1,pp) + new pairs ~ Poisson(lam) (approx), others Bin(n-1,pp)+Poisson(n q2 (1-pp)) ~ Bin(n-1,p)
    # P1 (planted) with binomial K: each vertex in K w.p. kap/n
    cdfW=binom.cdf(ths[:,None]-1-np.arange(0,80)[None,:],n-1,pp)        # P[deg_W <= th-1-j]
    pj=poisson.pmf(np.arange(0,80),lam)
    cdf_plant=(cdfW*pj[None,:]).sum(1)                                     # P[deg_W + Poi(lam) <= th-1]
    pj2=poisson.pmf(np.arange(0,80),n*q2*(1-pp))
    cdf_other=(cdfW*pj2[None,:]).sum(1)
    a=kap/n
    lP1=n*np.log(a*cdf_plant+(1-a)*cdf_other)
    lP2=n*binom.logcdf(ths-1,n-1,p)
    true=np.exp(lP2)-np.exp(lP1)
    i=int(np.argmax(true))
    th=ths[i]; pm0=np.exp(lP2[i])
    js=np.arange(2,80)
    rhs=n*a*pm0*np.sum(binom.pmf(th-js,n-1,pp)*np.exp(js*np.log(lam)-np.array([math.lgamma(j+1) for j in js])))
    line=f"n={n} kappa={kap} lam={lam:.2f}: true N*defect={N*true[i]:.4g} at th={th}; SMON multi-pair union bound N*RHS={N*rhs:.4g}; ratio {rhs/max(true[i],1e-300):.3g}"
    out.append(line); print(line,flush=True)
open('experiments/s41/r1236_out.txt','w').write("\n".join(out)+"\n")
