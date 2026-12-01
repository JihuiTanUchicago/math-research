# r414.py: R057 configurations where a pair does not share and a row is covered: patterns and examples.
import sys
from collections import Counter
src=open('r406.py').read().split("C=Counter(); ex={}")[0]
exec(src)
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
                    P=(L[i],L[j]); sh0=bool(set(m0)&set(m0b)); sh1=bool(set(P[0])&set(P[1]))
                    if sh0 and sh1: continue
                    r=rows(((m0,m0b),P))
                    if not r: continue
                    rel=[]
                    for x in P:
                        for y in (m0,m0b):
                            rel.append('=' if x==y else ('T' if canon(x)==canon(y) else ('s' if set(x)&set(y) else '.')))
                    key=(int(sh0),int(sh1),ty(m0),ty(m0b),ty(P[0]),ty(P[1]),''.join(rel),len(r))
                    C[key]+=1; ex.setdefault(key,[]).append((fm(m0)+'+'+fm(m0b),fm(P[0])+'+'+fm(P[1]),r))
for k,v in sorted(C.items()): print(k,v,ex[k][:1])
