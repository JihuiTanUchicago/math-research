# Round 1445: exact planted/null ratios of mixed-certificate gates (F present, N absent) on the slice G(n,m).
from itertools import combinations
from fractions import Fraction as Fr
from math import comb, exp
def ff(a,b):
    r=1
    for i in range(b): r*=a-i
    return r
def run(n,k,p,c,Ns):
    V=range(n); E=list(combinations(V,2)); M=len(E); m=round(p*M); K2=k*(k-1)//2
    F=set(combinations(range(c),2)); f=len(F)
    others=[e for e in E if not (e[0]<c and e[1]<c)]
    for nu in Ns:
        N=set(others[-nu:]) if nu else set()   # non-edges taken from the far end of the edge list
        null=Fr(ff(m,f)*ff(M-m,nu),ff(M,f+nu))
        tot=Fr(0); cnt=0
        for K in combinations(V,k):
            EK=set(combinations(K,2)); cnt+=1
            if N&EK: continue
            fp=len(F-EK)
            tot+=Fr(ff(m-K2,fp)*ff(M-m,nu),ff(M-K2,fp+nu))
        pl=tot/cnt
        R=pl/null
        if nu==0: R0=R
        bound=R0*exp(nu*K2/(M-f-K2))
        print(f"n={n} k={k} m={m} c={c} nu={nu:3d}  null={float(null):.3e} planted={float(pl):.3e} ratio={float(R):.4f} ratio/R0={float(R/R0):.4f} bound/R0={bound/float(R0):.4f}")
run(12,4,0.3,3,[0,1,2,5,10,20,40])
run(14,5,0.3,3,[0,1,5,20,50])
