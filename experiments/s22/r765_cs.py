import time, sys
cells=[(2,0,1),(2,3,2),(0,1,3),(0,2,0)]
pat={(2,0,1):([0,1],[1,2]),(2,3,2):([2],[0]),(0,1,3):([0,1],[1,2]),(0,2,0):([2],[0])}
lits={}
for x in cells:
    for i in range(3):
        lits[('b',x[1],i)] = int(i in pat[x][0]); lits[('c',x[2],i)] = int(i in pat[x][1])
import importlib, sys as _s
A = importlib.import_module(_s.argv[1])
for mod in (A,):
    t=time.time(); c=mod.core(cells,2,lits,1,3); print(mod.__name__, round(time.time()-t,1), len(c), flush=True)
