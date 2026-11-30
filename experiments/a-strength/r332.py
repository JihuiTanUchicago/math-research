# r332.py: CNF for "Q_p = T12 + T13 + T14 with flattening ranks r1, r2, r3" (balanced partition rank R_{2,2} of the MDS tensor)
# Q_p(a,b,c,d) = 1 iff c = a+b, d = a+2b (mod p).  usage: python3 r332.py p r1 r2 r3 out.cnf
import sys
from itertools import product
ARGV332=sys.argv[1:]
p,r1,r2,r3,out=int(ARGV332[0]),int(ARGV332[1]),int(ARGV332[2]),int(ARGV332[3]),ARGV332[4]
nv=0; cl=[]
def new():
    global nv; nv+=1; return nv
def AND(x,y):
    z=new(); cl.extend([[-z,x],[-z,y],[z,-x,-y]]); return z
def xor_clause(vs,rhs):
    k=len(vs)
    for mask in range(1<<k):
        if bin(mask).count('1')%2!=rhs: cl.append([(-v if mask>>i&1 else v) for i,v in enumerate(vs)])
def XOR(vs,rhs):
    vs=list(vs)
    if not vs:
        if rhs: cl.append([])
        return
    while len(vs)>4:
        z=new(); xor_clause(vs[:3]+[z],0); vs=vs[3:]+[z]
    xor_clause(vs,rhs)
pairings=[((0,1),(2,3))]*r1+[((0,2),(1,3))]*r2+[((0,3),(1,2))]*r3
F=[{k:new() for k in product(range(p),repeat=2)} for _ in pairings]
G=[{k:new() for k in product(range(p),repeat=2)} for _ in pairings]
for pt in product(range(p),repeat=4):
    a,b,c,d=pt
    rhs=1 if (c==(a+b)%p and d==(a+2*b)%p) else 0
    XOR([AND(F[k][(pt[P[0]],pt[P[1]])],G[k][(pt[R[0]],pt[R[1]])]) for k,(P,R) in enumerate(pairings)],rhs)
open(out,'w').write('p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
