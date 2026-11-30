# r400b.py: list multi-row configurations (graph criterion) by monomial types, and the path linking each covered row to ground.
import sys
src=open('r400.py').read().split("bad=0; cnt=0")[0]
exec(src)
G='yzw'
def nm(v): return G[v//p]+str(v%p)
def ty(m): return ''.join(sorted(G[v//p] for v in m))
from collections import Counter
C=Counter(); ex={}
for m0 in reps:
    for i,m1 in enumerate(cross):
        if m1==m0: continue
        for m2 in cross[i+1:]:
            if m2==m0: continue
            k1=None if set(m1)&set(m0) else canon(m1+m0); k2=None if set(m2)&set(m0) else canon(m2+m0)
            if (k1 is None)!=(k2 is None) or (k1 is not None and k1!=k2): continue
            g=graph_rows(m0,m1,m2)
            if len(g)>=2:
                key=(ty(m0),)+tuple(sorted([ty(m1),ty(m2)]))+(len(g),)
                C[key]+=1; ex.setdefault(key,[]).append((' '.join(map(nm,m0)),' '.join(map(nm,m1)),' '.join(map(nm,m2)),g))
for k,v in sorted(C.items()): print(k,v,ex[k][:3])
