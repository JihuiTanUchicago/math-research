# r336.py: sigma(Q_3) <= t with CryptoMiniSat (native XOR constraints, Gauss-Jordan).  Normalization as in r335.py.
# usage: python3 r336.py t [time_limit] [mode]     mode: full (default) | orbit s1 s2 (sum of the 3 translates of t products)
import sys,time
from itertools import combinations
import pycryptosat
ARGV336=sys.argv[1:]
p=3; t=int(ARGV336[0]); TL=float(ARGV336[1]) if len(ARGV336)>1 else 300
mode=ARGV336[2] if len(ARGV336)>2 else 'full'
n=4*p
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
S=pycryptosat.Solver(threads=1,time_limit=TL)
nv=0
def new():
    global nv; nv+=1; return nv
A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
cache={}
def AND(x,y):
    k=(min(x,y),max(x,y))
    if k not in cache:
        z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[k]=z
    return cache[k]
def terms_of(T):
    a,b,c,d=T; out=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t):
            out.append(AND(A[k][i],B[k][j])); out.append(AND(A[k][j],B[k][i]))
    return out
if mode=='full':
    for T in combinations(range(n),4):
        S.add_xor_clause(terms_of(T),frozenset(T) in Q)
    P0=pix[(0,p)]; P1=pix[(2*p,3*p)]
    S.add_clause([A[0][P0]]); S.add_clause([-B[0][P0]]); S.add_clause([B[0][P1]]); S.add_clause([-A[0][P1]])
    for k in range(1,t):
        for X in (A,B): S.add_clause([-X[k][P0]]); S.add_clause([-X[k][P1]])
    if t>=2:
        Q1=pix[(0,2*p)]; Q2=pix[(p,3*p)]
        S.add_clause([-B[1][Q1]])
        for k in range(2,t): S.add_clause([-A[k][Q1]]); S.add_clause([-B[k][Q1]])
        if t>=3:
            S.add_clause([-B[2][Q2]])
            for k in range(3,t): S.add_clause([-A[k][Q2]]); S.add_clause([-B[k][Q2]])
            v=[A[1][Q2],B[1][Q2],A[2][Q2]]
            for i in range(3):
                for j in range(i+1,3): S.add_clause([-v[i],-v[j]])
else:
    s1,s2=int(ARGV336[3]),int(ARGV336[4]); sh=(s1%p,s2%p,(s1+s2)%p,(s1+2*s2)%p)
    def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
    seen=set()
    for T in combinations(range(n),4):
        if T in seen: continue
        orb={tuple(sorted(tr(v,j) for v in T)) for j in range(p)}; seen|=orb
        ts=[]
        for T2 in orb: ts+=terms_of(T2)
        # an AND variable occurring twice cancels
        cnt={}
        for z in ts: cnt[z]=cnt.get(z,0)^1
        S.add_xor_clause([z for z,c in cnt.items() if c],frozenset(T) in Q)
t0=time.time(); sat,sol=S.solve()
print('mode',mode,ARGV336[3:],'t',t,'vars',nv,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat:
    print('v',''.join('1' if sol[i] else '0' for i in range(1,2*t*m+1)))
