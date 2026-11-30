# r348.py: sigma(Q_p) <= t with CryptoMiniSat (native XOR), general p.  usage: python3 r348.py p t time_limit [outfile]
import sys,time
from itertools import combinations
import pycryptosat
ARGV=sys.argv[1:]; p=int(ARGV[0]); t=int(ARGV[1]); TL=float(ARGV[2])
n=4*p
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
for T in combinations(range(n),4):
    a,b,c,d=T; ts=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
    S.add_xor_clause(ts,frozenset(T) in Q)
t0=time.time(); sat,sol=S.solve()
print('p',p,'t',t,'result',{True:'SAT',False:'UNSAT',None:'UNKNOWN'}[sat],'time %.1f'%(time.time()-t0),flush=True)
if sat:
    line='v '+''.join('1' if sol[i] else '0' for i in range(1,2*t*m+1))
    print(line)
