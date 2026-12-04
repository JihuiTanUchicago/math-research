# Induced matching number of the support of <n,n,n> = sum e_{ij} x e_{jk} x e_{ki}, by SAT (pysat RC2-free: incremental cardinality).
import sys, itertools
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
n=int(sys.argv[1]); target_max=int(sys.argv[2]) if len(sys.argv)>2 else n*n
cells=[((i,j),(j,k),(k,i)) for i in range(n) for j in range(n) for k in range(n)]
def solve(m):
    pool=IDPool(); cnf=CNF()
    s={c:pool.id(('s',c)) for c in cells}
    cov={}
    for f in range(3):
        for v in set(c[f] for c in cells):
            y=pool.id(('cov',f,v)); cov[(f,v)]=y
            inc=[s[c] for c in cells if c[f]==v]
            cnf.append([-y]+inc)
            for x in inc: cnf.append([y,-x])
            for a,b in itertools.combinations(inc,2): cnf.append([-a,-b])  # injective
    for c in cells:
        cnf.append([s[c]]+[-cov[(f,c[f])] for f in range(3)])
    card=CardEnc.atleast(lits=list(s.values()),bound=m,vpool=pool,encoding=EncType.seqcounter)
    cnf.extend(card.clauses)
    with Cadical153(bootstrap_with=cnf.clauses) as S:
        if S.solve():
            mod=set(l for l in S.get_model() if l>0)
            return [c for c in cells if s[c] in mod]
        return None
best=None
start=int(sys.argv[3]) if len(sys.argv)>3 else 1
for m in range(start,target_max+1):
    sol=solve(m)
    if sol is None: print(f"n={n}: no induced matching of size {m}"); break
    best=sol; print(f"n={n}: size {m} found",flush=True)
print("best",len(best),best)
