# r347.py: sample 3-product decompositions of Q' = Q_3 | x2 = 0 (11 variables) with random parity constraints; for each, take the
# pure data (delete x) and test (i) T_2 in W*U_0 (degree-one extension to x2), (ii) dimension data.
import sys,random
from itertools import combinations
import pycryptosat
from r341 import solve_affine,lin_quad,T,I2,NW,quad_quad_zero
ARGV=sys.argv[1:]; NS=int(ARGV[0]); rnd=random.Random(int(ARGV[1])); nx=int(ARGV[2]) if len(ARGV)>2 else 20
p=3;t=3; keep=[v for v in range(12) if v!=2]
Q={frozenset((a,3+b,6+(a+b)%3,9+(a+2*b)%3)) for a in range(2) for b in range(3)}
pairs=list(combinations(keep,2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
def rank(vs):
    b=[]
    for v in vs:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
for trial in range(NS):
    S=pycryptosat.Solver(threads=1,time_limit=60); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
    cache={}
    def AND(x,y):
        k=(min(x,y),max(x,y))
        if k not in cache:
            z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[k]=z
        return cache[k]
    for Tm in combinations(keep,4):
        a,b,c,d=Tm; ts=[]
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for k in range(t): ts.append(AND(A[k][i],B[k][j])); ts.append(AND(A[k][j],B[k][i]))
        S.add_xor_clause(ts,frozenset(Tm) in Q)
    allv=[v for X in (A,B) for r in X for v in r]
    for _ in range(nx): S.add_xor_clause(rnd.sample(allv,rnd.randint(2,5)),rnd.random()<0.5)
    sat,sol=S.solve()
    if not sat: print('trial',trial,sat,flush=True); continue
    FG=[]
    for k in range(t):
        pr=[]
        for X in (A,B):
            msk=0
            for i,(u,v) in enumerate(pairs):
                if sol[X[k][i]] and u>=3: msk|=1<<I2[(u-3,v-3)]
            pr.append(msk)
        FG.append(tuple(pr))
    assert quad_quad_zero(FG)
    cols=[]
    for i in range(t):
        for side in (0,1):
            for j in range(NW): cols.append(lin_quad(1<<j,FG[i][1-side]))
    res=[solve_affine(cols,T[a])[0] is not None for a in range(3)]
    d=len(solve_affine(cols,0)[1]); u0=rank([x for pr in FG for x in pr])
    print('trial',trial,'dim U0',u0,'syzygies',d,'dim W*U0',54-d,'T_a in W*U0:',res,flush=True)
