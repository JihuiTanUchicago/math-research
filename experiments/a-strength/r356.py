# r356.py: H-invariant balanced decompositions of Q_p over F_2 with prescribed flattening ranks (CryptoMiniSat).
# Q_p = T_12 + T_13 + T_14, each T invariant under translation by the codeword with parameters (s1,s2) (shift (s1,s2,s1+s2,s1+2s2)),
# rank(T_12 as [(a,b),(c,d)]) <= R1, rank(T_13 as [(a,c),(b,d)]) <= R2, rank(T_14 as [(a,d),(b,c)]) <= R3.
# usage: python3 r356.py p s1 s2 R1 R2 R3 [time]      (s1 = s2 = 0: no invariance required)
import sys,time
from itertools import product
import pycryptosat
A=sys.argv[1:]; p=int(A[0]); s1=int(A[1]); s2=int(A[2]); R=[int(A[3]),int(A[4]),int(A[5])]; TL=float(A[6]) if len(A)>6 else 120
sh=(s1%p,s2%p,(s1+s2)%p,(s1+2*s2)%p)
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
pts=list(product(range(p),repeat=4))
def canon(pt):
    if sh==(0,0,0,0): return pt
    return min(tuple((pt[g]+t*sh[g])%p for g in range(4)) for t in range(p))
orb={}
def var(tag,pt):
    k=(tag,canon(pt))
    if k not in orb: orb[k]=new()
    return orb[k]
splits=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
fac=[]
for k,(P1,P2) in enumerate(splits):
    F=[{q:new() for q in product(range(p),repeat=2)} for _ in range(R[k])]
    G=[{q:new() for q in product(range(p),repeat=2)} for _ in range(R[k])]
    fac.append((F,G))
for pt in pts:
    a,b,c,d=pt; target=(c==(a+b)%p and d==(a+2*b)%p)
    tv=[var(0,pt),var(2,pt)]            # T_12 and T_14 free invariant; T_13 = Q + T_12 + T_14
    for k,(P1,P2) in enumerate(splits):
        F,G=fac[k]
        ts=[AND(F[r][(pt[P1[0]],pt[P1[1]])],G[r][(pt[P2[0]],pt[P2[1]])]) for r in range(R[k])]
        if k==0: S.add_xor_clause(ts+[tv[0]],False)
        elif k==2: S.add_xor_clause(ts+[tv[1]],False)
        else: S.add_xor_clause(ts+tv,target)
t0=time.time(); sat,sol=S.solve()
print('p',p,'shift',sh,'ranks',R,'total',sum(R),'->',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'%.1fs'%(time.time()-t0),flush=True)
