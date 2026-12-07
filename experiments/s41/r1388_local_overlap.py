# Local overlap degree D = Delta/mu of plucked (non-robust) families.
# (A) CLQF clique families (no robust kernel, R412) at threshold density: D = sum_(s=2)^(l-1) C(l,s) C(u-l,l-s) p^(C(l,2)-C(s,2)),
#     u from R412's construction; compare with ln(1/beta) ~ (ln n)^2 and with 2^l.
# (B) Recursion bound from Janson + non-robustness: mu_B <= max(2 L1, 2 M_B L1), M_B = sum over larger kernels; report the
#     resulting bound on D for the same parameters (Phi(b) recursion with binomial multiplicities).
import mpmath as mp, math, sys
sys.path.insert(0,"experiments/s41")
mp.mp.dps=420
from r1370_clique_family import check, lC
def D_clique(n,k,l,u):
    lp=-2*mp.log(n)/(k-1)
    return mp.fsum(mp.exp(lC(l,s)+lC(u-l,l-s)+(math.comb(l,2)-math.comb(s,2))*lp) for s in range(2,l))
def recursion(l,L1):
    Phi={l-1:L1}
    for b in range(l-2,1,-1):
        Mb=sum(math.comb(l-b,bp-b)*Phi[bp] for bp in range(b+1,l))
        Phi[b]=max(2*L1,2*Mb*L1)
    return sum(math.comb(l,b)*Phi[b] for b in range(2,l))
print("regime n k l: u, D = Delta/mu (CLQF family), ln(1/beta) ~ (ln n)^2, recursion bound on D, 2^l")
for e in (64,256):
    n=mp.mpf(2)**e; ln=mp.log(n); L1=float(ln*ln)
    for name,k in (("ln n",int(ln)),("(ln n)^1.5",int(ln**1.5)),("(ln n)^2",int(ln*ln))):
        for l in sorted(set([max(3,int(mp.sqrt(k))),int(mp.sqrt(k*ln)),int(2*mp.sqrt(k*ln))])):
            if l>=k or l>2500: continue
            r=check(n,k,l)
            if r is None: continue
            u,lF,lMb,c=r
            if lMb>=0: continue    # only valid CLQF certificates
            D=D_clique(n,k,l,u)
            rb=recursion(l,L1) if l<=60 else float('inf')
            print(f"{name:10s} n=2^{e} k={k} l={l}: u={mp.nstr(u,4)} D={mp.nstr(D,4)} ln(1/beta)~{L1:.0f} recursion={rb:.3e} 2^l=10^{l*math.log10(2):.1f}")
