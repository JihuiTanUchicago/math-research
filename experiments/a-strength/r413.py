# r413.py: both-sharing R057 configurations: does the size-3 component of K0 contain K1? where are the rows?
import sys
from collections import Counter
src=open('r412.py').read().split("C=Counter()")[0]
exec(src)
def comp(pairs,K):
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
    return seen
rowset=set(rowc)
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
                    S=comp(((m0,m0b),(m1,m2)),K0)
                    if len(S)>1:
                        mid=[v for v in S if v not in (K0,K1)]
                        C[('K1 in comp',K1 in S,'K0 row',K0 in rowset,'K1 row',K1 in rowset,'middle rows',sum(v in rowset for v in mid))]+=1
                    else:
                        C[('singleton','K0 row',K0 in rowset)]+=1
for k,v in sorted(C.items(),key=str): print(k,v)
