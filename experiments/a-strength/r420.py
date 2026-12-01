# r420.py: remaining R057 configurations (a disjoint pair, different/different, not P=P'): sizes and yzw/row content of the
# components of grounded classes.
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
                    sh0=bool(set(m0)&set(m0b)); sh1=bool(set(c)&set(d))
                    if (sh0 and sh1) or ty(m0)==ty(m0b) or ty(c)==ty(d) or {c,d}=={m0,m0b}: continue
                    adj={}; ground=set()
                    for (a,b) in ((m0,m0b),(c,d)):
                        for t in range(n):
                            ca=None if t in a else canon((t,)+a); cb=None if t in b else canon((t,)+b)
                            if ca is not None and cb is not None:
                                if ca!=cb: adj.setdefault(ca,set()).add(cb); adj.setdefault(cb,set()).add(ca)
                            elif ca is not None: ground.add(ca)
                            elif cb is not None: ground.add(cb)
                    seen=set(ground); st=list(ground)
                    while st:
                        v=st.pop()
                        for w in adj.get(v,()):
                            if w not in seen: seen.add(w); st.append(w)
                    yzw_extra=sum(1 for v in seen-ground if len({x//p for x in v})==3)
                    rows_extra=sum(1 for a in range(p) if rowc[a] in seen-ground)
                    C[(len(ground),len(seen)-len(ground),yzw_extra,rows_extra)]+=1
for k,v in sorted(C.items()): print('(grounded classes, other classes in their components, of which yzw, of which rows):',k,v)
