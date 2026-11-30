# Round 84b: multigraded ansatz for the pairing (u0,u3),(u1,u),(u2,x').
import itertools, sys, json
from fractions import Fraction
exec(open('r84.py').read().split("\nif __name__=='__main__':")[0])
def vec(mask):
    return [Fraction((mask>>i)&1) for i in range(NV)]
Tm=sorted(T)
# constraint rows (must vanish on gradings): T monomial differences; pair sums differences
rows=[]
for m in Tm[1:]: rows.append([a-b for a,b in zip(vec(m),vec(Tm[0]))])
ps=[M(F[0],F[1]),M(F[2],F[3]),M(F[4],F[5])]
for p in ps[1:]: rows.append([a-b for a,b in zip(vec(p),vec(ps[0]))])
def rref(rows):
    R=[r[:] for r in rows]; piv=[]; r=0
    for c in range(NV):
        p=next((i for i in range(r,len(R)) if R[i][c]!=0),None)
        if p is None: continue
        R[r],R[p]=R[p],R[r]; inv=1/R[r][c]; R[r]=[x*inv for x in R[r]]
        for i in range(len(R)):
            if i!=r and R[i][c]!=0:
                f=R[i][c]; R[i]=[a-f*b for a,b in zip(R[i],R[r])]
        piv.append(c); r+=1
    return R[:r],piv
R,piv=rref(rows)
print('constraint rank',len(R),' grading lattice rank',NV-len(R))
def inspan(v):
    v=v[:]
    for row,c in zip(R,piv):
        if v[c]!=0:
            f=v[c]; v=[a-f*b for a,b in zip(v,row)]
    return all(x==0 for x in v)
allowed=[]
for i in range(6):
    A=[]
    for m in quad:
        if m&(1<<F[i]): continue      # f*m = 0 anyway: invisible in (L) but can matter in (S); handle separately
        v=[a+b-c for a,b,c in zip(vec(m),vec(1<<F[i]),vec(Tm[0]))]
        if inspan(v): A.append(m)
    allowed.append(A)
    print(names[F[i]],len(A),':',' , '.join(show({m}) for m in A))
json.dump(allowed,open('r84_allowed.json','w'))
