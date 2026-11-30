# r329.py: CNF for sigma(Q) <= t, n variables (families from the owner's experiments/exterior-lb/pilot.py)
# usage: python3 r329.py family n t out.cnf     (family: xor | ap)
import sys
from itertools import combinations
ARGV329=sys.argv[1:]
fam,n,t,out=ARGV329[0],int(ARGV329[1]),int(ARGV329[2]),ARGV329[3]
def xor_planes(n): return {frozenset(s) for s in combinations(range(n),4) if s[0]^s[1]^s[2]^s[3]==0}
def cyclic_ap(n):
    Q=set()
    for a in range(n):
        for d in range(1,n):
            s=frozenset((a+i*d)%n for i in range(4))
            if len(s)==4: Q.add(s)
    return Q
Q={'xor':xor_planes,'ap':cyclic_ap}[fam](n)
pairs=list(combinations(range(n),2)); pix={p:i for i,p in enumerate(pairs)}; m=len(pairs)
nv=0
def new():
    global nv; nv+=1; return nv
A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
cl=[]
def AND(x,y):
    z=new(); cl.extend([[-z,x],[-z,y],[z,-x,-y]]); return z
def xor_clause(vs,rhs):
    # direct encoding of XOR(vs) = rhs
    k=len(vs)
    for mask in range(1<<k):
        if bin(mask).count('1')%2!=rhs:   # assignment with parity != rhs is forbidden
            cl.append([(-v if mask>>i&1 else v) for i,v in enumerate(vs)])
def XOR(vs,rhs):
    vs=list(vs)
    while len(vs)>4:
        z=new(); xor_clause(vs[:3]+[z],0); vs=vs[3:]+[z]
    xor_clause(vs,rhs)
for S in combinations(range(n),4):
    terms=[]
    a,b,c,d=S
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t):
            terms.append(AND(A[k][i],B[k][j])); terms.append(AND(A[k][j],B[k][i]))
    XOR(terms,1 if frozenset(S) in Q else 0)
# symmetry breaking (Sp(2t) acts transitively on nonzero functionals): at pair 0 only A_1 may be nonzero
for k in range(t):
    cl.append([-B[k][0]])
    if k: cl.append([-A[k][0]])
open(out,'w').write('p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
print(fam,n,t,'vars',nv,'clauses',len(cl),'monomials',len(Q))
