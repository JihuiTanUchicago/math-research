# r332d.py: CNF for sigma(Q_p) <= t, unrestricted quadrics on n = 4p variables (x_a = a, y_b = p+b, z_c = 2p+c, w_d = 3p+d)
import sys
from itertools import combinations
ARGV332D=sys.argv[1:]
p,t,out=int(ARGV332D[0]),int(ARGV332D[1]),ARGV332D[2]
n=4*p
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
nv=0; cl=[]
def new():
    global nv; nv+=1; return nv
A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
def AND(x,y):
    z=new(); cl.extend([[-z,x],[-z,y],[z,-x,-y]]); return z
def xor_clause(vs,rhs):
    k=len(vs)
    for mask in range(1<<k):
        if bin(mask).count('1')%2!=rhs: cl.append([(-v if mask>>i&1 else v) for i,v in enumerate(vs)])
def XOR(vs,rhs):
    vs=list(vs)
    while len(vs)>4:
        z=new(); xor_clause(vs[:3]+[z],0); vs=vs[3:]+[z]
    xor_clause(vs,rhs)
for S in combinations(range(n),4):
    a,b,c,d=S; terms=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t):
            terms.append(AND(A[k][i],B[k][j])); terms.append(AND(A[k][j],B[k][i]))
    XOR(terms,1 if frozenset(S) in Q else 0)
for k in range(t):
    cl.append([-B[k][0]])
    if k: cl.append([-A[k][0]])
open(out,'w').write('p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
print('p',p,'t',t,'vars',nv,'clauses',len(cl))
