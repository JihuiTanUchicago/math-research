# r421.py: remaining R057 configurations: for each grounded class G, every occurrence of a translate of a monomial
# u in {a,b,c,d} inside G, classified: 'grounding' (third variable lies in the partner of u, after translation),
# 'loop' ([t u] = [t u'] same class), 'edge' (a genuine edge).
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
                    pairs=((m0,m0b),(c,d)); ground=set()
                    for (a,b) in pairs:
                        for t in range(n):
                            if (t in a)!=(t in b): ground.add(canon((t,)+(b if t in a else a)))
                    for G in ground:
                        for (A,B) in pairs:
                            for (u,u2) in ((A,B),(B,A)):
                                for e in range(p):
                                    U=tuple(tr(v,e) for v in u)
                                    if set(U)<=set(G):
                                        t=(set(G)-set(U)).pop(); t0=tr(t,(p-e)%p)
                                        if t0 in u2: kind='grounding'
                                        elif canon((t0,)+u)==canon((t0,)+u2): kind='loop'
                                        else: kind='EDGE'
                                        C[kind]+=1
print('p',p,'lambda',lam,dict(C))
