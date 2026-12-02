import sys, time
exec(open('r598_cex.py').read().split('H=[(0,0,0)')[0])
exec(open('r572_subrank.py').read().split('tests = {')[0].split('def subrank_ge')[0])
parts=[[0,1],[2,3],[4,5]]; E=[(0,2),(0,4),(1,2),(1,3),(1,5),(2,5),(3,4),(3,5)]
pid={v:(i,j) for i,p in enumerate(parts) for j,v in enumerate(p)}
E2=[(pid[u],pid[v]) for u,v in E]; V=sorted({x for e in E2 for x in e}); dims,cells=graph_tensor(V,E2)
p=int(sys.argv[1]); t=time.time(); r,m=Qge(dims,cells,4,p)
print(f"F{p}: dims {dims}, Q>=4 ? {r} [{time.time()-t:.0f}s]")
if m is not None: print(m)
