# r349.py: orbit gadget search for Q_p (R034 generalization).  One product AB; its orbit under the translation b -> b+1
# (labels: x fixed, y+1, z+1, w+2) must satisfy: sum of the p translates = (code monomials of the rows in ROWS) + (terms of x-degree 2).
# The x-degree-2 residual is corrected afterwards by products x_a x_a' * N.   usage: python3 r349.py p rows(comma) time_limit [k]
# k = number of independent products in the block (default 1).
import sys,time
from itertools import combinations
import pycryptosat
ARGV=sys.argv[1:]; p=int(ARGV[0]); ROWS=[int(c) for c in ARGV[1].split(',')]; TL=float(ARGV[2]); k=int(ARGV[3]) if len(ARGV)>3 else 1
free2=int(ARGV[4]) if len(ARGV)>4 else 1
n=4*p; sh=(0,1,1,2)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in ROWS for b in range(p)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
A=[[new() for _ in range(m)] for _ in range(k)]; B=[[new() for _ in range(m)] for _ in range(k)]
cache={}
def AND(x,y):
    kk=(min(x,y),max(x,y))
    if kk not in cache:
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[kk]=z
    return cache[kk]
# only x variables of the chosen rows may be used
for i,(u,v) in enumerate(pairs):
    if (u<p and u not in ROWS) or (v<p and v not in ROWS):
        for q in range(k): S.add_clause([-A[q][i]]); S.add_clause([-B[q][i]])
seen=set(); neq=0
for T in combinations(range(n),4):
    if T in seen: continue
    orb={tuple(sorted(tr(v,j) for v in T)) for j in range(p)}; seen|=orb
    xdeg=sum(1 for v in T if v<p)
    if xdeg==2 and free2: continue
    if any(v<p and v not in ROWS for v in T): continue
    cnt={}
    for T2 in orb:
        a,b,c,d=T2
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for q in range(k):
                for z in (AND(A[q][i],B[q][j]),AND(A[q][j],B[q][i])): cnt[z]=cnt.get(z,0)^1
    vs=[z for z,c in cnt.items() if c]
    rhs=frozenset(T) in Q
    if vs: S.add_xor_clause(vs,rhs)
    elif rhs: print('IMPOSSIBLE equation'); sys.exit()
    neq+=1
t0=time.time(); sat,sol=S.solve()
print('p',p,'rows',ROWS,'k',k,'equations',neq,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat:
    nm=lambda i:'xyzw'[i//p]+str(i%p)
    for q in range(k):
        print('A%d ='%q,' + '.join(nm(u)+nm(v) for i,(u,v) in enumerate(pairs) if sol[A[q][i]]))
        print('B%d ='%q,' + '.join(nm(u)+nm(v) for i,(u,v) in enumerate(pairs) if sol[B[q][i]]))
    print('v',''.join('1' if sol[i] else '0' for i in range(1,2*k*m+1)))
