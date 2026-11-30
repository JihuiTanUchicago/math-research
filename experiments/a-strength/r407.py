# r407.py: component statistics for r405 configurations: max rows in one component; rows by pair-sharing pattern.
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
def comps(pairs):
    parent={}
    def find(x):
        while parent.setdefault(x,x)!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    ground=set()
    for (a,b) in pairs:
        for t in range(n):
            ca=None if t in a else canon((t,)+a); cb=None if t in b else canon((t,)+b)
            if ca is not None and cb is not None:
                if ca!=cb:
                    ra,rb=find(ca),find(cb)
                    if ra!=rb: parent[ra]=rb
            elif ca is not None: ground.add(ca)
            elif cb is not None: ground.add(cb)
    rc=Counter(find(rowc[a]) for a in range(p))
    return ground,rc,find
maxrows_comp=Counter(); bypat=Counter()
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
                    m1,m2=L[i],L[j]
                    ground,rc,find=comps(((m0,m0b),(m1,m2)))
                    groots={find(g) for g in ground}
                    mr=max([rc[r] for r in groots]+[0]); maxrows_comp[mr]+=1
                    nrows=sum(rc[r] for r in groots)
                    pat=(int(bool(set(m0)&set(m0b))),int(bool(set(m1)&set(m2))))
                    bypat[(pat,nrows)]+=1
print('p',p,'lambda',lam,'max rows in one grounded component:',dict(maxrows_comp))
print('(pair0 shares, pair1 shares), rows -> count:',dict(sorted(bypat.items())))
