# Round 927: Lemma K data on small R218 gadgets Z(phi) (F2, conflict-budgeted SAT; None = unknown).
import sys, random, itertools, time
from collections import Counter
import numpy as np
from pysat.formula import IDPool
from pysat.solvers import Glucose4
import r663_claw as R
src=open('r925_acycgadget.py').read().split('T0=time.time()')[0]
src=src.replace("rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); st=Counter()","")
exec(src)
rng=random.Random(int(sys.argv[1])); LIM=float(sys.argv[2]); BUD=int(sys.argv[3]); st=Counter(); T0=time.time()
def model(dims, cells, r):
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
while time.time()-T0<LIM:
    nv=3; nc=rng.randint(1,2)
    try: cells=build(nv,nc)
    except AssertionError: continue
    if cells is None: continue
    H,dims=R.relabel(cells); d=dims[0]; nu=R.nuind(H)
    one=[p for p in range(d) if sum(1 for x in H if x[0]==p)==1]
    st[('cells',len(H),'groups',d,'one-cell groups',len(one),'nu',nu)]+=1
    up=model(dims,H,nu+1)
    st[('Q >= nu+1 over F2',up)]+=1
    if up is not False: continue      # need Q = nu certified
    if nu>=d: continue
    # which single-group deletions keep Q = nu
    keep=[p for p in range(d) if model(dims,[x for x in H if x[0]!=p],nu)]
    st[('some deletion keeps Q',bool(keep))]+=1
    st[('every one-cell-group deletion keeps Q', all(p in keep for p in one))]+=1
    print(len(H),d,len(one),nu,'keep',len(keep),'of',d,round(time.time()-T0),flush=True)
print('STATS'); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
