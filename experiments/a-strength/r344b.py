# r344b.py: search for a rank-4 kernel lift F^G + F'^G' (FG + F'G' = 0, independent) on n variables with FULL linear support n:
# for every nonzero functional phi some contraction iota_phi(X) is nonzero, X in {F,G,F',G'}.
import sys,time
from itertools import combinations
import pycryptosat
ARGV=sys.argv[1:]; n=int(ARGV[0]); TL=float(ARGV[1])
pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
def new(): nv[0]+=1; return nv[0]
X=[[new() for _ in range(m)] for _ in range(4)]
def AND(x,y):
    z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); return z
for T in combinations(range(n),4):
    a,b,c,d=T; ts=[]
    for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
        i,j=pix[P],pix[P2]
        for (f,g) in ((0,1),(2,3)): ts.append(AND(X[f][i],X[g][j])); ts.append(AND(X[f][j],X[g][i]))
    S.add_xor_clause(ts,False)
# independence of the four quadrics: every nonzero combination is nonzero
for c in range(1,16):
    ors=[]
    for i in range(m):
        z=new(); S.add_xor_clause([z]+[X[f][i] for f in range(4) if c>>f&1],False); ors.append(z)
    S.add_clause(ors)
# full support
for phi in range(1,1<<n):
    ors=[]
    for f in range(4):
        for j in range(n):
            vs=[X[f][pix[(min(j,k),max(j,k))]] for k in range(n) if k!=j and phi>>k&1]
            if vs:
                z=new(); S.add_xor_clause([z]+vs,False); ors.append(z)
    S.add_clause(ors)
t0=time.time(); sat,sol=S.solve()
print('n',n,'rank-4 kernel with full support:',{True:'EXISTS',False:'NONE (UNSAT)',None:'UNKNOWN'}[sat],'%.1fs'%(time.time()-t0))
if sat:
    for f,nm in enumerate(['F ','G ',"F'","G'"]): print(nm,' + '.join('v%dv%d'%pairs[i] for i in range(m) if sol[X[f][i]]))
