# Round 1447: theta_F exactly, and core conditioning of shared non-edges on the slice G(n,m).
from itertools import combinations
from fractions import Fraction as Fr
def ff(a,b):
    r=1
    for i in range(b): r*=a-i
    return r
def theta(n,k,p,c):
    E=list(combinations(range(n),2)); M=len(E); m=round(p*M); K2=k*(k-1)//2
    F=set(combinations(range(c),2))
    W={}; tot=Fr(0)
    for K in combinations(range(n),k):
        EK=set(combinations(K,2)); fp=len(F-EK)
        w=Fr(ff(m-K2,fp),ff(M-K2,fp)); W[K]=(w,EK); tot+=w
    wc=sum(w for K,(w,EK) in W.items() if set(range(c))<=set(K))/tot
    for name,e in [("touching V(F)",(0,c)),("outside V(F)",(c,c+1))]:
        th=sum(w for K,(w,EK) in W.items() if e in EK)/tot
        print(f"n={n} k={k} m={m} c={c} theta[{name}]={float(th):.4f}  (k-c)/n={(k-c)/n:.4f} K2/M={K2/M:.4f}  P_w[V(F) in K]={float(wc):.4f}")
theta(12,4,0.3,3); theta(14,5,0.3,3); theta(16,5,0.3,3)
# core conditioning: gates g_i = (triangle T_i present) AND (common N0 absent), triangles pairwise disjoint
def corr(Mtot,m,f1,f2,a,nu1,nu2,s):
    x12=Fr(ff(m,f1+f2-a)*ff(Mtot-m,nu1+nu2-s),ff(Mtot,f1+f2-a+nu1+nu2-s))
    x1=Fr(ff(m,f1)*ff(Mtot-m,nu1),ff(Mtot,f1+nu1)); x2=Fr(ff(m,f2)*ff(Mtot-m,nu2),ff(Mtot,f2+nu2))
    return x12/(x1*x2)
n=200; M=n*(n-1)//2; m=round(0.1353*M)
for s in [0,10,50,200,1000]:
    un=corr(M,m,3,3,0,s,s,s)            # unconditioned, gates share the s non-edges
    co=corr(M-s,m,3,3,0,0,0,0)           # conditioned on N0 absent: slice on M-s pairs, plain triangles
    print(f"n={n} s={s}: C_X unconditioned={float(un):.4f}  conditioned on N0={float(co):.6f}")
