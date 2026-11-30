# r340.py: case (rho,r) = (5,4) for deletion of group g: sigma(Q_3) <= 3 with the PURE part of A_1 (pairs avoiding group g) equal to 0.
# usage: python3 r340.py maxdeg time_limit [g] [extra]   maxdeg: keep equations with at most maxdeg variables of group g (4 = all)
# extra=1: also require the kernel to be exactly <A_1> is NOT imposed (superset: covers every case where the kernel is nonzero).
import sys,time
from itertools import combinations
import pycryptosat
ARGV340=sys.argv[1:]
p=3; t=3; maxdeg=int(ARGV340[0]); TL=float(ARGV340[1]); g=int(ARGV340[2]) if len(ARGV340)>2 else 0
n=12
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
cache={}
def AND(x,y):
    k=(min(x,y),max(x,y))
    if k not in cache:
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[k]=z
    return cache[k]
for i,(u,v) in enumerate(pairs):
    if u//p!=g and v//p!=g: S.add_clause([-A[0][i]])
neq=0
for T in combinations(range(n),4):
    if sum(1 for v in T if v//p==g)>maxdeg: continue
    a,b,c,d=T; ts=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
    S.add_xor_clause(ts,frozenset(T) in Q); neq+=1
t0=time.time(); sat,sol=S.solve()
print('pure(A1)=0, group',g,'maxdeg',maxdeg,'equations',neq,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat: print('v',''.join('1' if sol[i] else '0' for i in range(1,2*t*m+1)))
