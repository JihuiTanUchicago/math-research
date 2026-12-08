# Round 1446: null and planted correlations of two mixed-certificate gates sharing a edges and s non-edges (slice G(n,m)).
from itertools import combinations
from fractions import Fraction as Fr
def ff(a,b):
    r=1
    for i in range(b): r*=a-i
    return r
def probs(n,k,m,F,N):
    E=list(combinations(range(n),2)); M=len(E); K2=k*(k-1)//2; f=len(F); nu=len(N)
    null=Fr(ff(m,f)*ff(M-m,nu),ff(M,f+nu))
    tot=Fr(0); c=0
    for K in combinations(range(n),k):
        EK=set(combinations(K,2)); c+=1
        if N&EK: continue
        fp=len(F-EK); tot+=Fr(ff(m-K2,fp)*ff(M-m,nu),ff(M-K2,fp+nu))
    return null, tot/c
def run(n,k,p,a_share,nu,s):
    E=list(combinations(range(n),2)); M=len(E); m=round(p*M)
    F1={(0,1),(0,2),(1,2)}
    F2={(0,1),(0,3),(1,3)} if a_share==1 else ({(3,4),(3,5),(4,5)} if a_share==0 else F1|set())
    pool=[e for e in E if min(e)>=6]
    common=set(pool[:s]); N1=common|set(pool[s:nu]); N2=common|set(pool[nu:2*nu-s])
    x1,y1=probs(n,k,m,F1,N1); x2,y2=probs(n,k,m,F2,N2); x12,y12=probs(n,k,m,F1|F2,N1|N2)
    CX=x12/(x1*x2); CY=y12/(y1*y2)
    print(f"n={n} k={k} m={m} shared_edges={a_share} nu={nu} s={s}: C_X={float(CX):.4f} C_Y={float(CY):.4f} C_Y/C_X={float(CY/CX):.4f} (1-p_slice)^-s={float((Fr(M,M-m))**s):.4f}")
for a in [0,1]:
    for s in [0,2,4,8]:
        run(12,4,0.3,a,8,s)
