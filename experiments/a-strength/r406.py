# r406.py (round 391): list the two-row configurations of r405 (|P'|=|P|=2) by type/sharing pattern at given p, lambda.
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
GN='yzw'
def nm(v): return GN[v//p]+str(v%p)
def fm(m): return nm(m[0])+nm(m[1])
def ty(m): return ''.join(sorted(GN[v//p] for v in m))
C=Counter(); ex={}
for m0 in reps:
    for m0b in cross:
        if m0b==m0: continue
        groups={}
        for m in cross:
            s=set()
            for mm in (m0,m0b):
                k=q(m,mm)
                if k is not None: s^={k}
            groups.setdefault(frozenset(s),[]).append(m)
        for L in groups.values():
            for i in range(len(L)):
                for j in range(i+1,len(L)):
                    r=rows(((m0,m0b),(L[i],L[j])))
                    if len(r)==2:
                        P=(L[i],L[j]); Pp=(m0,m0b)
                        shp=''.join('1' if set(x)&set(y) else '0' for x in P for y in Pp)
                        key=(ty(m0),ty(m0b),ty(P[0]),ty(P[1]),shp, int(bool(set(m0)&set(m0b))), int(bool(set(P[0])&set(P[1]))))
                        C[key]+=1; ex.setdefault(key,[]).append((fm(m0)+'+'+fm(m0b),fm(P[0])+'+'+fm(P[1]),r))
for k,v in sorted(C.items()): print(k,v,ex[k][:2])
