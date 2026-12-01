# r412.py: both-sharing R057 configurations: size and yzw content of the component of K0 = [s x y] (and K1).
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
def comp_info(pairs,K):
    adj={}
    for (a,b) in pairs:
        for t in range(n):
            if t in a or t in b: continue
            ca=canon((t,)+a); cb=canon((t,)+b)
            if ca!=cb: adj.setdefault(ca,set()).add(cb); adj.setdefault(cb,set()).add(ca)
    seen={K}; st=[K]
    while st:
        v=st.pop()
        for w in adj.get(v,()):
            if w not in seen: seen.add(w); st.append(w)
    yzw=sum(1 for v in seen if len({x//p for x in v})==3)
    rows=sum(1 for a in range(p) if rowc[a] in seen)
    return len(seen),yzw,rows
C=Counter()
for m0 in reps:
    for m0b in cross:
        if m0b==m0 or not set(m0)&set(m0b): continue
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
                    m1,m2=L[i],L[j]
                    if not set(m1)&set(m2): continue
                    K0=canon(tuple(set(m0)|set(m0b))); K1=canon(tuple(set(m1)|set(m2)))
                    for K in (K0,K1):
                        C[comp_info(((m0,m0b),(m1,m2)),K)]+=1
for k,v in sorted(C.items()): print('(component size, yzw classes, rows):',k,v)
