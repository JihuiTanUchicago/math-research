# r418.py: check Lemma Z: if both pairs consist of monomials of equal type, no row is covered (all R057 configurations).
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
ty=lambda m: tuple(sorted(v//p for v in m))
C=Counter()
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
                    c,d=L[i],L[j]
                    key=(ty(m0)==ty(m0b), ty(c)==ty(d))
                    C[(key,len(rows(((m0,m0b),(c,d)))))]+=1
for k,v in sorted(C.items()): print('(pi0 same type, pi1 same type), rows:',k,v)
