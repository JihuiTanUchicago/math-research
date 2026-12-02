# Subrank >= q over F_p (small p) via one-hot SAT encoding
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from pysat.card import CardEnc
def Qge_sat(dims,cells,q,p):
    pool=IDPool(); cl=[]
    def elem():
        v=[pool.id(('e',len(pool.obj2id),k)) for k in range(p)]
        cl.extend(CardEnc.equals(v,1,vpool=pool).clauses); return v
    def op(a,b,f):
        c=elem()
        for i in range(p):
            for j in range(p): cl.append([-a[i],-b[j],c[f(i,j)]])
        return c
    def const(val):
        v=elem(); cl.append([v[val]]); return v
    M=[[[elem() for a in range(dims[f])] for i in range(q)] for f in range(3)]
    for idx in itertools.product(range(q),repeat=3):
        acc=None
        for (a,b,c) in cells:
            t=op(op(M[0][idx[0]][a],M[1][idx[1]][b],lambda x,y:x*y%p),M[2][idx[2]][c],lambda x,y:x*y%p)
            acc=t if acc is None else op(acc,t,lambda x,y:(x+y)%p)
        want=1 if len(set(idx))==1 else 0
        cl.append([acc[want]])
    s=Cadical153(bootstrap_with=cl); r=s.solve(); s.delete(); return r
if __name__=="__main__":
    exec(open('r572_subrank.py').read().split('tests = {')[0].split('def subrank_ge')[0])
    parts=[[0,1],[2,3],[4,5]]; E=[(0,2),(0,4),(1,2),(1,3),(1,5),(2,5),(3,4),(3,5)]
    pid={v:(i,j) for i,p in enumerate(parts) for j,v in enumerate(p)}
    E2=[(pid[u],pid[v]) for u,v in E]; V=sorted({x for e in E2 for x in e}); dims,cells=graph_tensor(V,E2)
    p=int(sys.argv[1]); q=int(sys.argv[2]); t=time.time()
    print(f"F{p}: dims {dims} Q>={q}? {Qge_sat(dims,cells,q,p)} [{time.time()-t:.0f}s]",flush=True)
