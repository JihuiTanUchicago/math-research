import time, sys
exec(open('r572_subrank.py').read().split('tests = {')[0])
W=[(0,0,1),(1,0,0),(0,1,0)]
def dsum(d1,c1,d2,c2): return [d1[i]+d2[i] for i in range(3)], c1+[(a+d1[0],b+d1[1],c+d1[2]) for a,b,c in c2]
def gt(E): V=sorted({x for e in E for x in e}); return graph_tensor(V,E)
As={'P4path':gt([((0,0),(1,0)),((1,0),(2,0)),((2,0),(0,1)),((0,1),(1,1))]),
    'C5':gt([((0,0),(1,0)),((1,0),(0,1)),((0,1),(1,1)),((1,1),(2,0)),((2,0),(0,0))]),
    'K3+pendant':gt([((0,0),(1,0)),((1,0),(2,0)),((0,0),(2,0)),((2,0),(0,1))]),
    'unit2':([2,2,2],[(0,0,0),(1,1,1)]),
    'W(+)unit1':dsum([2,2,2],W,[1,1,1],[(0,0,0)])}
qA={'P4path':2,'C5':2,'K3+pendant':2,'unit2':2,'W(+)unit1':2}
names=sys.argv[1:]
for nm in names:
    d,c=dsum(*As[nm],[2,2,2],W); t=time.time()
    r=subrank_ge(d,c,qA[nm]+2); print(f"A={nm} (Q(A)={qA[nm]}): Q_F2(A (+) W) >= Q(A)+2 ? {r} [{time.time()-t:.0f}s]",flush=True)
