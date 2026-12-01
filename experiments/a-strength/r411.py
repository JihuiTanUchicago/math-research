# r411.py: for r405 configurations, which grounded classes matter? rows with all grounds vs with grounds of pi0 only / pi1 only.
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
def rows2(pairs,use):
    parent={}
    def find(x):
        while parent.setdefault(x,x)!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    ground=set()
    for idx,(a,b) in enumerate(pairs):
        for t in range(n):
            ca=None if t in a else canon((t,)+a); cb=None if t in b else canon((t,)+b)
            if ca is not None and cb is not None:
                if ca!=cb:
                    ra,rb=find(ca),find(cb)
                    if ra!=rb: parent[ra]=rb
            elif idx in use:
                if ca is not None: ground.add(ca)
                elif cb is not None: ground.add(cb)
    g={find(x) for x in ground}
    return tuple(a for a in range(p) if find(rowc[a]) in g)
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
                    pr=((m0,m0b),(L[i],L[j]))
                    full=rows2(pr,{0,1})
                    if not full: continue
                    r0=rows2(pr,{0}); r1=rows2(pr,{1})
                    pat=(int(bool(set(m0)&set(m0b))),int(bool(set(L[i])&set(L[j]))))
                    C[(pat,len(full),len(r0),len(r1),len(set(r0)|set(r1))==len(full))]+=1
for k,v in sorted(C.items()): print('(share0,share1), rows, rows from pi0 grounds only, from pi1 grounds only, union equals full:',k,v)
