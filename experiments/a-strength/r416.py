# r416.py: both-sharing R057 configurations: classify every pi1-edge at K0 by the pair of K0 used and the orientation,
# and every further edge at v (beyond the one back to K0) and at K1.
import sys
from collections import Counter
src=open('r413.py').read().split("rowset=set(rowc)")[0]
exec(src)
C=Counter()
for m0 in reps:
    for m0b in cross:
        if m0b==m0 or not set(m0)&set(m0b): continue
        s0=(set(m0)&set(m0b)).pop(); x0=(set(m0)-{s0}).pop(); y0=(set(m0b)-{s0}).pop()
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
                    K0set=(s0,x0,y0)
                    for (u,uu) in ((m1,m2),(m2,m1)):
                        z=(set(u)-{s1}).pop(); w=(set(uu)-{s1}).pop()
                        for e in range(p):
                            S1,Z=tr(s1,e),tr(z,e)
                            if S1 in K0set and Z in K0set:
                                t=[v for v in K0set if v not in (S1,Z)][0]
                                W=tr(w,e)
                                if t==W: kind='grounding'
                                else:
                                    pr=frozenset((S1,Z))
                                    pname='{s,x}' if pr==frozenset((s0,x0)) else ('{s,y}' if pr==frozenset((s0,y0)) else '{x,y}')
                                    kind=(pname,'s->s' if S1==s0 else 's->other')
                                C[kind]+=1
print('p',p,'lambda',lam,dict(C))
