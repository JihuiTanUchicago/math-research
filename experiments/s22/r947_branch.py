# Round 947 (item 25): R136 gadget for multiset clauses (literals may repeat; size-1/2 clauses padded by repetition).
# Usage: python3 r947_branch.py "<formula>" BUDGET   formula like "x0 x0 x0 ; -x0 -x0 -x0"
import sys, itertools, time, random
from collections import Counter, defaultdict
from pysat.formula import IDPool
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
sys.path.insert(0,'review866')
from pat import tight
src=open('r925_acycgadget.py').read().split('def acyclic23')[0]
src=src.replace("rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); st=Counter()","rng=random.Random(1)")
src=src.replace("    clauses=[]\n    for _ in range(nc):\n        vs=rng.sample(range(nv),3); clauses.append([(v,rng.random()<0.5) for v in vs])\n","    clauses=CL\n")
exec(src)
def parse(s):
    return [[(int(l.lstrip('-x')), not l.startswith('-')) for l in c.split()] for c in s.split(';')]
def nuind(H):
    N={i:set() for i in range(len(H))}
    for i,j in itertools.combinations(range(len(H)),2):
        if any(H[i][f]==H[j][f] for f in range(3)): N[i].add(j); N[j].add(i)
    best=0
    for k in range(1,len(H)+1):
        pool=IDPool(); x=[pool.id(i) for i in range(len(H))]; cl=[]
        for i in N:
            for j in N[i]:
                if i<j: cl.append([-x[i],-x[j]])
            if len(N[i])==3: cl.append([x[i]]+[-x[j] for j in N[i]])
        cl+=CardEnc.atleast(lits=x,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses
        S=Glucose4(bootstrap_with=cl); ok=S.solve(); S.delete()
        if not ok: return best
        best=k
    return best
def model(dims, cells, r, BUD):
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    S = Glucose4(bootstrap_with=cl); S.conf_budget(BUD); ok = S.solve_limited(); S.delete(); return ok
def relabel(H):
    maps=[{v:i for i,v in enumerate(sorted({e[f] for e in H},key=str))} for f in range(3)]
    return [tuple(maps[f][e[f]] for f in range(3)) for e in H],[len(m) for m in maps]
if __name__=='__main__':
    CL=parse(sys.argv[1]); BUD=int(sys.argv[2])
    nv=1+max(v for c in CL for v,_ in c)
    cells=build(nv,len(CL))
    if cells is None: print('colouring failed'); sys.exit()
    H,dims=relabel(cells)
    deg=max(max(Counter(c[f] for c in H).values()) for f in range(3))
    lin=all(sum(x[f]==y[f] for f in range(3))<=1 for x,y in itertools.combinations(H,2))
    t=sum(2*len([1 for c in CL for v,_ in c if v==x]) for x in range(nv))
    nu=nuind(H)
    print('formula',sys.argv[1],'cells',len(H),'dims',dims,'deg',deg,'linear',lin,'t',t,'nu_ind',nu,flush=True)
    T0=time.time(); r=model(dims,H,nu+1,BUD)
    print('Q>=nu+1 over F2:',r,'time',round(time.time()-T0,1),flush=True)
