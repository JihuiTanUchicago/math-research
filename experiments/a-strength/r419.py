# r419.py: remaining R057 configurations (not both-sharing, not equal/equal, not P=P'): for each covered row, which lines
# of the four monomials pass through it, is it a grounded class, and the size of its component.
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
ty=lambda m: tuple(sorted(v//p for v in m))
def online(r,m):
    return any(canon((t,)+m)==r for t in range(n) if t not in m)
def info(pairs):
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
    g={find(x) for x in ground}
    return [(a,rowc[a] in ground) for a in range(p) if find(rowc[a]) in g]
C=Counter(); tot=Counter()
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
                    if sh0 and sh1: continue
                    if ty(m0)==ty(m0b) and ty(c)==ty(d): continue
                    if {c,d}=={m0,m0b}: continue
                    R=info(((m0,m0b),(c,d)))
                    kind=('mixed' if (ty(m0)==ty(m0b))!=(ty(c)==ty(d)) else 'diff/diff', 'pi0 shares' if sh0 else 'pi0 disjoint','pi1 shares' if sh1 else 'pi1 disjoint')
                    tot[(kind,len(R))]+=1
                    for (a,gr) in R:
                        r=rowc[a]
                        lines=''.join(str(k) for k,m in enumerate((m0,m0b,c,d)) if online(r,m))
                        C[(kind,'grounded' if gr else 'not grounded','on lines of '+lines)]+=1
for k,v in sorted(tot.items()): print('configurations',k,v)
for k,v in sorted(C.items()): print('covered row',k,v)
