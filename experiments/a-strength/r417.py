# r417.py: R057 configurations with pi0=(m0,m0') disjoint: partner class of (m1,m2) (section 53) vs rows; also pi1 sharing or not.
import sys
from collections import Counter
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
def pat(m,a,b):
    return ('S' if set(m)&set(a) else '0')+('S' if set(m)&set(b) else '0')
def selfc(m,a,b): return pat(m,a,b)=='00' and canon(m+a)==canon(m+b)
C=Counter()
for m0 in reps:
    for m0b in cross:
        if m0b==m0 or set(m0)&set(m0b): continue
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
                    pc,pd=pat(c,m0,m0b),pat(d,m0,m0b)
                    if pc in('SS',) or selfc(c,m0,m0b):
                        cls='1:'+('SS' if pc=='SS' else 'sc')+'/'+('SS' if pd=='SS' else 'sc')
                    elif pc==pd and pc in ('S0','0S'): cls='2'
                    elif {pc,pd}=={'S0','0S'}: cls='3'+('(P=P\')' if {c,d}=={m0,m0b} else '')
                    elif pc=='00' and pd=='00': cls='4'
                    else: cls='?'+pc+pd
                    r=rows(((m0,m0b),(c,d)))
                    C[(cls,'pi1 shares' if set(c)&set(d) else 'pi1 disjoint',len(r))]+=1
for k,v in sorted(C.items()): print(k,v)
