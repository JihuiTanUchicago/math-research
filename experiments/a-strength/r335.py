# r335.py: sigma(Q_3) <= t with stronger symmetry breaking.
# Normalization (valid for t >= 1): the coefficient of x0y0z0w0 is 1, so for one of the three pairings (P,P') the column vectors
# phi_P, phi_P' in F_2^{2t} have omega = 1; monomial automorphisms of the tetracode fixing the zero codeword act as S_4 on the four
# coordinates (checked below), so the pairing may be taken to be 12|34; Sp(2t,2) then moves (phi_P, phi_P') to (e_1, f_1).
# Then Sp(2t-2,2) on the remaining rows: at column Q1 the remaining part may be taken 0 or e_2; at column Q2: 0, e_2, f_2 or e_3.
import sys
from itertools import combinations,permutations,product
ARGV335=sys.argv[1:]
p=3; t=int(ARGV335[0]); out=ARGV335[1]; extra=int(ARGV335[2]) if len(ARGV335)>2 else 1
C={(a,b,(a+b)%p,(a+2*b)%p) for a in range(p) for b in range(p)}
# check: for every coordinate permutation there are signs making it an automorphism of C
for perm in permutations(range(4)):
    assert any({tuple((s[i]*c[perm[i]])%p for i in range(4)) for c in C}==C for s in product((1,2),repeat=4)),perm
n=4*p
Q={frozenset((c[0],p+c[1],2*p+c[2],3*p+c[3])) for c in C}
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
P0=pix[(0,p)]; P1=pix[(2*p,3*p)]          # x0y0 and z0w0
cl.append([A[0][P0]]); cl.append([-B[0][P0]]); cl.append([B[0][P1]]); cl.append([-A[0][P1]])
for k in range(1,t):
    for X in (A,B):
        cl.append([-X[k][P0]]); cl.append([-X[k][P1]])
if extra and t>=2:
    Q1=pix[(0,2*p)]; Q2=pix[(p,3*p)]      # x0z0, y0w0
    cl.append([-B[1][Q1]])
    for k in range(2,t): cl.append([-A[k][Q1]]); cl.append([-B[k][Q1]])
    if t>=3:
        cl.append([-B[2][Q2]])
        for k in range(3,t): cl.append([-A[k][Q2]]); cl.append([-B[k][Q2]])
        v=[A[1][Q2],B[1][Q2],A[2][Q2]]
        for i in range(3):
            for j in range(i+1,3): cl.append([-v[i],-v[j]])
open(out,'w').write('p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
print('t',t,'vars',nv,'clauses',len(cl))
