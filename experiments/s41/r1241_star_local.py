# Round 1241: star-local candidates against the relative condition of Lemma RCH (R305), exact binomial computation.
# (A) single-vertex threshold m = [deg(1) >= th]: planted Pr = (1-a) T(p') + a T(p' + (1-p') a), random Pr = T(p) (and p + delta);
#     T(q) = Pr[Bin(n-1, q) >= th]; a = kappa/n, p = p' + (1-p') a^2; I(m) = dT/dp.
# (B) star in a fixed set A of size s: m = [|N(1) cap A| >= th], same with n-1 replaced by s.
# Report max over th of N*(planted - random) at delta = 0, the RCH allowance tau(1 + Delta I) with tau = 1, Delta = 0.1, and
# the worst ratio N*defect / allowance.
import numpy as np, math
from scipy.stats import binom
out=[]
p=0.55; Dl=0.1
for n in (100,1000,10000,100000,1000000):
    N=n*(n-1)/2; kap=math.ceil(2*math.log(n)/math.log(1/0.6))+2; a=kap/n
    pp=(p-a*a)/(1-a*a)
    for label,M in (('deg(1)',n-1),('|N(1) cap A|, s=n/kap',max(2,int(n/kap))),('|N(1) cap A|, s=sqrt n',max(2,int(math.sqrt(n))))):
        ths=np.arange(0,M+1)
        T=lambda q: binom.sf(ths-1,M,q)
        plant=(1-a)*T(pp)+a*T(pp+(1-pp)*a)
        rand=T(p)
        h=1e-6; I=(T(p+h)-T(p-h))/(2*h)
        D=N*(plant-rand); allow=1+Dl*I
        i=int(np.argmax(D/allow))
        line=f"n={n} kappa={kap} {label}: max N*defect={D.max():.4g}; at worst ratio th={ths[i]}: N*defect={D[i]:.4g}, allowance={allow[i]:.4g}, ratio={D[i]/allow[i]:.4g}"
        out.append(line); print(line,flush=True)
open('experiments/s41/r1241_out.txt','w').write("\n".join(out)+"\n")
