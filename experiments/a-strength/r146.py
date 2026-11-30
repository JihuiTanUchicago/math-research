import itertools
# (2) minimal graphs on 5 vertices with stc = 3
V=5; E=list(itertools.combinations(range(V),2))
def blocks():
    B=set()
    for v in range(V):
        inc=[e for e in E if v in e]
        for r in range(1,len(inc)+1):
            for s in itertools.combinations(inc,r): B.add(frozenset(s))
    for t in itertools.combinations(range(V),3): B.add(frozenset(itertools.combinations(t,2)))
    return B
BL=blocks()
from functools import lru_cache
@lru_cache(None)
def stc(g):
    if not g: return 0
    e=min(g); best=9
    for b in BL:
        if e in b and b<=g: best=min(best,1+stc(g-b))
    return best
def canon(g):
    return min(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in g)) for p in itertools.permutations(range(V)))
def nu(g):
    return max(len(m) for r in range(3) for m in itertools.combinations(g,r) if len({v for e in m for v in e})==2*len(m))
seen={}; 
for r in range(1,11):
    for g in itertools.combinations(E,r):
        c=canon(g)
        if c in seen: continue
        seen[c]=(stc(frozenset(g)),nu(g))
three=[c for c,(s,n) in seen.items() if s>=3]
def sub(c):
    out=[]
    for i in range(len(c)):
        g=c[:i]+c[i+1:]
        if g: out.append(canon(g))
    return out
mins=[c for c in three if all(seen[d][0]<3 for d in sub(c))]
print('graphs on 5 vertices up to iso:',len(seen),'| with stc >= 3:',len(three),'| max stc',max(s for s,n in seen.values()))
for c in mins: print(' minimal stc>=3:',c,'stc',seen[c][0],'nu',seen[c][1],'edges',len(c))
