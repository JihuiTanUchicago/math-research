import sys
from collections import Counter
src=open('r412.py').read().split("C=Counter()")[0]
exec(src)
GN='yzw'
def nm(v): return GN[v//p]+str(v%p)
def fc(c): return ''.join(nm(x) for x in c)
def fm(m): return nm(m[0])+nm(m[1])
shown=Counter()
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
                    K0=canon(tuple(set(m0)|set(m0b)))
                    edges=[]
                    for idx,(a,b) in enumerate(((m0,m0b),(m1,m2))):
                        for t in range(n):
                            if t in a or t in b: continue
                            ca=canon((t,)+a); cb=canon((t,)+b)
                            if ca!=cb: edges.append((idx,ca,cb,t))
                    seen={K0}; ch=True
                    while ch:
                        ch=False
                        for e in edges:
                            if (e[1] in seen)!=(e[2] in seen): seen|={e[1],e[2]}; ch=True
                    if len(seen)==3:
                        key=tuple(sorted(e[0] for e in edges if e[1] in seen))
                        shown[key]+=1
                        if shown[key]<=2:
                            print('P\'=',fm(m0),'+',fm(m0b),' P=',fm(m1),'+',fm(m1 if False else m2),' K0=',fc(K0),' edges:',[(e[0],fc(e[1]),fc(e[2]),nm(e[3])) for e in edges if e[1] in seen])
print(dict(shown))
