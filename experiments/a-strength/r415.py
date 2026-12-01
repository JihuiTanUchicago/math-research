# r415.py: in both-sharing R057 configurations with a joined component {K0,v,K1}: is some monomial of P a translate of one of P'?
# and with the shared variables matching (g^e s' = s)?
import sys
from collections import Counter
src=open('r413.py').read().split("rowset=set(rowc)")[0]
exec(src)
def tr_of(m,mm):
    for e in range(p):
        if tuple(sorted(tr(v,e) for v in m))==tuple(sorted(mm)): return e
    return None
C=Counter()
for m0 in reps:
    for m0b in cross:
        if m0b==m0 or not set(m0)&set(m0b): continue
        s0=(set(m0)&set(m0b)).pop()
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
                    s1=(set(m1)&set(m2)).pop()
                    K0=canon(tuple(set(m0)|set(m0b)))
                    S=comp(((m0,m0b),(m1,m2)),K0)
                    if len(S)==1: continue
                    found='none'
                    for x in (m1,m2):
                        for y in (m0,m0b):
                            e=tr_of(x,y)
                            if e is not None:
                                found='translate, shared variables match' if tr(s1,e)==s0 else 'translate, shared variables differ'
                    C[found]+=1
print('p',p,'lambda',lam,dict(C))
