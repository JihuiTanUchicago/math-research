# Round 924: random d = 6 two-cell acyclic tight supports without PIM, nu_ind = 5, with a hard F2 restriction to <5>
# (no zero A-column). Stored in r924_cases6.pkl.
import sys, time, pickle, random, itertools
from collections import Counter
import numpy as np
sys.path.insert(0,'review866')
from pat import support, linear_ok, connected, has_pim, tight
import r663_claw as R
from r698_pure import model
d=6; rng=random.Random(int(sys.argv[1])); LIM=float(sys.argv[2]); T0=time.time(); st=Counter(); CASES=[]
def acyclic(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
def rmatch(n):
    idx=list(range(n)); rng.shuffle(idx); k=rng.randint(n//2-1,n//2)
    return [tuple(sorted((idx[2*i],idx[2*i+1]))) for i in range(k)]
while time.time()-T0<LIM:
    cells=support(d,rmatch(2*d),rmatch(2*d)); st['tried']+=1
    if not linear_ok(cells) or not connected(cells) or not acyclic(cells) or has_pim(cells,d): continue
    if not tight(cells): continue
    H,dims=R.relabel(cells); nu=R.nuind(H); st[('nu',nu)]+=1
    if nu!=d-1: continue
    out=model(dims,H,nu)
    if out is None: st['none']+=1; continue
    A,B,C=out
    if any(not A[:,p].any() for p in range(d)): st['zero col']+=1; continue
    kap=next(v for v in itertools.product((0,1),repeat=d) if any(v) and not ((A@np.array(v))%2).any())
    CASES.append((H,dims,A,B,C,kap,None)); st['hard']+=1
    pickle.dump(CASES,open('r924_cases6.pkl','wb'))
    if st['hard']%5==0: print(dict(st),round(time.time()-T0),flush=True)
print('FINAL',dict(st),round(time.time()-T0))
