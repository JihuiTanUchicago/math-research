# Over F2: Chow rank of block-trilinear cubic f_T vs tensor rank R(T). SAT with formal polynomial coefficients.
import itertools, sys, time, random
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def decomp(dims, T, r, block):
    n=sum(dims); off=[0,dims[0],dims[0]+dims[1]]
    pool=IDPool(); cl=[]
    L=[[[pool.id(('L',i,j,v)) for v in range(n)] for j in range(3)] for i in range(r)]
    if block:
        for i in range(r):
            for j in range(3):
                for v in range(n):
                    if not (off[j]<=v<off[j]+dims[j]): cl.append([-L[i][j][v]])
    target={}
    for (a,b,c),val in T.items():
        if val%2: target[tuple(sorted((a+off[0],b+off[1],c+off[2])))]=1
    def AND(xs):
        v=pool.id(('and',)+tuple(xs)); cl.extend([[-v,x] for x in xs]); cl.append([v]+[-x for x in xs]); return v
    def XOR(xs):
        if not xs: return None
        cur=xs[0]
        for x in xs[1:]:
            y=pool.id(('x',cur,x)); cl.extend([[-y,cur,x],[-y,-cur,-x],[y,-cur,x],[y,cur,-x]]); cur=y
        return cur
    for m in itertools.combinations_with_replacement(range(n),3):
        terms=[]
        for i in range(r):
            for perm in set(itertools.permutations(m)):
                terms.append(AND([L[i][0][perm[0]],L[i][1][perm[1]],L[i][2][perm[2]]]))
        x=XOR(terms); want=target.get(m,0)
        if x is None:
            if want: return False
        else: cl.append([x] if want else [-x])
    s=Cadical153(bootstrap_with=cl); res=s.solve(); s.delete(); return res
def rank(dims,T,block,maxr=8):
    for r in range(0,maxr+1):
        if decomp(dims,T,r,block): return r
    return None
W={(1,0,0):1,(0,1,0):1,(0,0,1):1}
MM2={}
for i,j,k in itertools.product(range(2),repeat=3): MM2[(2*i+j,2*j+k,2*k+i)]=1
cases=[("W",[2,2,2],W),("unit2",[2,2,2],{(0,0,0):1,(1,1,1):1})]
rng=random.Random(4)
for t in range(5):
    cases.append((f"rand2x2x2.{t}",[2,2,2],{c:1 for c in itertools.product(range(2),repeat=3) if rng.random()<0.5}))
for t in range(3):
    cases.append((f"rand3x3x3.{t}",[3,3,3],{c:1 for c in itertools.product(range(3),repeat=3) if rng.random()<0.3}))
if len(sys.argv)>1: cases.append(("MM2",[4,4,4],MM2))
for name,d,T in cases:
    t0=time.time(); R=rank(d,T,True); C=rank(d,T,False); print(f"{name}: R_F2={R} Chow_F2={C} [{time.time()-t0:.0f}s]",flush=True)
