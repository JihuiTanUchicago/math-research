# r339.py: sigma(pi(Q_3)) <= t for the coordinate restriction pi killing a list of variables, CryptoMiniSat.
# variables: x_a = a, y_b = 3+b, z_c = 6+c, w_d = 9+d.   usage: python3 r339.py t time_limit killed(comma list, '-' for none) [sb]
import sys,time
from itertools import combinations
import pycryptosat
ARGV339=sys.argv[1:]
p=3; t=int(ARGV339[0]); TL=float(ARGV339[1]); killed=set() if ARGV339[2]=='-' else {int(c) for c in ARGV339[2].split(',')}
sb=int(ARGV339[3]) if len(ARGV339)>3 else 1
keep=[v for v in range(12) if v not in killed]
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
Q={q for q in Q if not q&killed}
pairs=list(combinations(keep,2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
cache={}
def AND(x,y):
    k=(min(x,y),max(x,y))
    if k not in cache:
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[k]=z
    return cache[k]
for T in combinations(keep,4):
    a,b,c,d=T; ts=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
    S.add_xor_clause(ts,frozenset(T) in Q)
if sb:   # Sp(2t,2) transitive on nonzero functionals: at the first pair only A_1 may be nonzero
    for k in range(t):
        S.add_clause([-B[k][0]])
        if k: S.add_clause([-A[k][0]])
t0=time.time(); sat,sol=S.solve()
print('killed',sorted(killed),'n',len(keep),'monomials',len(Q),'t',t,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat: print('v',''.join('1' if sol[i] else '0' for i in range(1,2*t*m+1)))
