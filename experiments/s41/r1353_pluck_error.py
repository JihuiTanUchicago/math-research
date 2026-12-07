# Per-gate plucking error at constant density (F193's constant). A sunflower of r clique indicators [Y u P_i] (core |Y| = c, disjoint
# petals of size x - c) is replaced by the core indicator [Y] (Razborov-type plucking). Error under G(n, p):
#   Pr[[Y] = 1, no [Y u P_i]] = p^C(c,2) (1 - p^e)^r,  e = C(x,2) - C(c,2) pairs per petal (disjoint petals: independent).
# Exhaustive check at n = 7 (x = 4, c = 2, r = 2 petals of size 2 on disjoint vertex pairs, core {0,1}), then the asymptotic requirement:
# error <= 1/N needs r >= p^(-e) (ln N + C(c,2) ln(1/p)), i.e. r of order 2^e ln N at p = 1/2.
import itertools, math, numpy as np
n=7; E=list(itertools.combinations(range(n),2)); Ne=len(E); idx={e:i for i,e in enumerate(E)}
def cm(S): return sum(1<<idx[e] for e in itertools.combinations(sorted(S),2))
X=np.arange(1<<Ne,dtype=np.int64)
core=[0,1]; petals=[[2,3],[4,5]]
Y=cm(core); terms=[cm(core+P) for P in petals]
inY=(X&Y)==Y; anyT=np.zeros(1<<Ne,bool)
for t in terms: anyT|=(X&t)==t
err=np.mean(inY & ~anyT)
c,x,r=2,4,2; e=math.comb(x,2)-math.comb(c,2)
print(f"n=7 exhaustive: Pr[[Y] and no term] = {err:.6f}; formula p^C(c,2)(1-p^e)^r = {0.5**math.comb(c,2)*(1-0.5**e)**r:.6f}")
for l in [4,8,12,16,20]:
    for cfrac in [0.25,0.5]:
        c=max(2,int(cfrac*l)); e=math.comb(l,2)-math.comb(c,2)
        for n_ in [10**4,10**12]:
            N=n_*n_/2
            r_needed=2**e*(math.log(N)+math.comb(c,2)*math.log(2))
            print(f"x=l={l} c={c} e={e} n={n_:.0e}: error with r petals = 2^-{math.comb(c,2)} (1-2^-{e})^r; r needed for error <= 1/N: {r_needed:.3e} (log10 {math.log10(r_needed):.1f}); n = 10^{math.log10(n_):.0f}")
