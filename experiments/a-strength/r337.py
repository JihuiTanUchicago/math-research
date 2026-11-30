# r337.py: sample 3-product decompositions of x0*T, T = y0z0w0 + y1z1w2 + y2z2w1 (10 variables: 0 = x0, 1..3 = y, 4..6 = z, 7..9 = w)
# with CryptoMiniSat and random parity constraints; print invariants of each solution.
import sys,random
from itertools import combinations
import pycryptosat
ARGV337=sys.argv[1:]
NS=int(ARGV337[0]); seed=int(ARGV337[1]); t=3; n=10
Q={frozenset((0,1+b,4+b,7+(2*b)%3)) for b in range(3)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
rnd=random.Random(seed)
def rank(vs):
    b=[]
    for v in vs:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
def brank(Fset):   # rank of a bivector given as set of pairs
    rows=[0]*n
    for (i,j) in Fset: rows[i]^=1<<j; rows[j]^=1<<i
    return rank(rows)
for trial in range(NS):
    S=pycryptosat.Solver(threads=1,time_limit=60); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
    def AND(x,y):
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
    for T in combinations(range(n),4):
        a,b,c,d=T; ts=[]
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
        S.add_xor_clause(ts,frozenset(T) in Q)
    allv=[v for X in (A,B) for r in X for v in r]
    for _ in range(int(ARGV337[2]) if len(ARGV337)>2 else 40):
        S.add_xor_clause(rnd.sample(allv,rnd.randint(2,6)),rnd.random()<0.5)
    sat,sol=S.solve()
    if not sat: print('trial',trial,sat); continue
    fac=[]
    for X in (A,B):
        for k in range(t): fac.append({pairs[i] for i in range(m) if sol[X[k][i]]})
    # order: A1,A2,A3,B1,B2,B3
    lin=[sum(1<<(j-1) for (i,j) in f if i==0) for f in fac]            # x0 * linear part, as bitmask over the 9 W variables
    quad=[sum(1<<pix[q] for q in f if q[0]!=0) for f in fac]
    L=rank(lin); U0=rank(quad); U=rank([sum(1<<pix[q] for q in f) for f in fac])
    # is L spanned by coordinate vectors?  count coordinate vectors inside L
    basis=[]
    for v in lin:
        for w in basis: v=min(v,v^w)
        if v: basis.append(v)
    def inL(v):
        for w in basis: v=min(v,v^w)
        return v==0
    coords=[j for j in range(9) if inL(1<<j)]
    print('trial',trial,'dimL',L,'coords in L',coords,'dimU0',U0,'dimU',U,'ranks F',[brank({q for q in f if q[0]!=0}) for f in fac],flush=True)
