# r333.py: CNF for "Q_p = sum over the p translates (by a subgroup of code translations) of a block of k products".
# usage: python3 r333.py p k s1 s2 out.cnf   (translation by the codeword with parameters (s1,s2): shift (s1, s2, s1+s2, s1+2 s2))
import sys
from itertools import combinations
ARGV333=sys.argv[1:]
p,k,s1,s2,out=int(ARGV333[0]),int(ARGV333[1]),int(ARGV333[2]),int(ARGV333[3]),ARGV333[4]
n=4*p; sh=(s1%p,s2%p,(s1+s2)%p,(s1+2*s2)%p)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
nv=0; cl=[]
def new():
    global nv; nv+=1; return nv
A=[[new() for _ in range(m)] for _ in range(k)]; B=[[new() for _ in range(m)] for _ in range(k)]
def AND(x,y):
    z=new(); cl.extend([[-z,x],[-z,y],[z,-x,-y]]); return z
def xor_clause(vs,rhs):
    kk=len(vs)
    for mask in range(1<<kk):
        if bin(mask).count('1')%2!=rhs: cl.append([(-v if mask>>i&1 else v) for i,v in enumerate(vs)])
def XOR(vs,rhs):
    vs=list(vs)
    while len(vs)>4:
        z=new(); xor_clause(vs[:3]+[z],0); vs=vs[3:]+[z]
    xor_clause(vs,rhs)
seen=set()
for S in combinations(range(n),4):
    if S in seen: continue
    orb={tuple(sorted(tr(v,j) for v in S)) for j in range(p)}; seen|=orb
    terms=[]
    for T in orb:
        a,b,c,d=T
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for q in range(k):
                terms.append(AND(A[q][i],B[q][j])); terms.append(AND(A[q][j],B[q][i]))
    # sum over translates of P at S = sum over the orbit of the coefficients of P (each |orbit| divides p; multiplicity p/|orbit| is odd)
    XOR(terms,1 if frozenset(S) in Q else 0)
open(out,'w').write('p cnf %d %d\n'%(nv,len(cl))+''.join(' '.join(map(str,c))+' 0\n' for c in cl))
print('p',p,'k',k,'shift',sh,'vars',nv,'clauses',len(cl))
