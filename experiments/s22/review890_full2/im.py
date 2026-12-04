import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
def run(n,K):
    T=[(i,j,k) for i in range(n) for j in range(n) for k in range(n)]
    cells=[((i,j),(j,k),(k,i)) for (i,j,k) in T]
    pool=IDPool(); s=[pool.id(('s',a)) for a in range(len(cells))]
    cl=[]
    by=[{} ,{} ,{}]
    for a,c in enumerate(cells):
        for f in range(3): by[f].setdefault(c[f],[]).append(a)
    for f in range(3):
        for v,L in by[f].items():
            for a,b in itertools.combinations(L,2): cl.append([-s[a],-s[b]])
    for y,c in enumerate(cells):
        for t1 in by[0][c[0]]:
            for t2 in by[1][c[1]]:
                for t3 in by[2][c[2]]:
                    if y in (t1,t2,t3): continue
                    cl.append([-s[t1],-s[t2],-s[t3],s[y]])
    card=CardEnc.atleast(lits=s,bound=K,vpool=pool,encoding=EncType.seqcounter)
    with Cadical153(bootstrap_with=cl+card.clauses) as S:
        r=S.solve()
        sol=None
        if r:
            m=set(x for x in S.get_model() if x>0); sol=[cells[a] for a in range(len(cells)) if s[a] in m]
        return r,sol
for n,K in [(int(a.split(':')[0]),int(a.split(':')[1])) for a in sys.argv[1:]]:
    r,sol=run(n,K); print(n,K,r, sol if (r and n==3) else '')
