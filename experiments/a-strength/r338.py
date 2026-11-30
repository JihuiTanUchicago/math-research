# r338.py: relaxations of "sigma(Q_3) <= 3" by degree in chosen variable groups, CryptoMiniSat.
# usage: python3 r338.py maxdeg time_limit [groups]   keep only the equations whose monomial has at most maxdeg variables from
# the listed groups (default group 0 = x); maxdeg = 4 is the full problem.  Normalization as in r335 (valid for the full problem and
# for every relaxation that keeps the equation of x0y0z0w0 ... the normalization only uses that coefficient and Sp(6,2)).
import sys,time
from itertools import combinations
import pycryptosat
ARGV338=sys.argv[1:]
p=3; t=3; maxdeg=int(ARGV338[0]); TL=float(ARGV338[1]); groups=[int(c) for c in (ARGV338[2] if len(ARGV338)>2 else '0')]
norm=int(ARGV338[3]) if len(ARGV338)>3 else 1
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
neq=0
for T in combinations(range(n),4):
    if any(sum(1 for v in T if v//p==g)>maxdeg for g in groups): continue
    a,b,c,d=T; ts=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
    S.add_xor_clause(ts,frozenset(T) in Q); neq+=1
if norm:
    P0=pix[(0,p)]; P1=pix[(2*p,3*p)]
    S.add_clause([A[0][P0]]); S.add_clause([-B[0][P0]]); S.add_clause([B[0][P1]]); S.add_clause([-A[0][P1]])
    for k in range(1,t):
        for X in (A,B): S.add_clause([-X[k][P0]]); S.add_clause([-X[k][P1]])
t0=time.time(); sat,sol=S.solve()
print('maxdeg',maxdeg,'groups',groups,'equations',neq,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat: print('v',''.join('1' if sol[i] else '0' for i in range(1,2*t*m+1)))
