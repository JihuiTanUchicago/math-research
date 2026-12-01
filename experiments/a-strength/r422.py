# r422.py: remaining R057 configurations by partner class (section 53) and shared-variable group pattern:
# number of configurations, max rows, and whether s0 = s1 (the groups shared by the two types of each pair).
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
ty=lambda m: tuple(sorted(v//p for v in m))
def sgroup(m,mm): return (set(v//p for v in m)&set(v//p for v in mm)).pop()
def pat(m,a,b): return ('S' if set(m)&set(a) else '0')+('S' if set(m)&set(b) else '0')
C=Counter(); M={}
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
                    if sh0: A,B,X,Y=c,d,m0,m0b   # make (A,B) the disjoint pair
                    else: A,B,X,Y=m0,m0b,c,d
                    k=tuple(sorted((pat(X,A,B),pat(Y,A,B))))
                    key=(k,'partner shares' if set(X)&set(Y) else 'partner disjoint','s0=s1' if sgroup(A,B)==sgroup(X,Y) else 's0!=s1')
                    r=len(rows(((m0,m0b),(c,d))))
                    C[key]+=1; M[key]=max(M.get(key,0),r)
for k,v in sorted(C.items()): print(k,'configurations',v,'max rows',M[k])
