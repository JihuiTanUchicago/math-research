exec(open('r572_subrank.py').read().split('tests = {')[0])
import random, time
exec(open('r580_asym.py').read().split('# sanity')[0])
exec(open('r601_mf.py').read().split('rng=random.Random(1)')[0].split("exec(")[0]) if False else None
def conv(parts,E):
    pid={v:(i,j) for i,p in enumerate(parts) for j,v in enumerate(p)}
    return [(pid[u],pid[v]) for u,v in E]
parts=[[0,1],[2,3],[4,5]]; E=[(0,2),(0,4),(1,2),(1,3),(1,5),(2,5),(3,4),(3,5)]
E2=conv(parts,E); V=sorted({x for e in E2 for x in e}); dims,cells=graph_tensor(V,E2)
t=time.time(); print("nu=3, min m_f=4: Q_F2>=4 ?",subrank_ge(dims,cells,4),f"[{time.time()-t:.0f}s]")
