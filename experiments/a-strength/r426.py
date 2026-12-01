# r426.py: find 3-row configurations (monomial P', P of sharing monomials) at lambda=2 and print their kinds.
import sys,random,itertools
random.seed(7); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
from collections import Counter
C=Counter(); shown=0
for m0 in reps:
    u0,v0=m0; U,V=u0//p,v0//p
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    def kind(m):
        gs={x//p for x in m}
        if gs=={U,V}: return 'a' if u0 in m else 'b'
        return 'g' if u0 in m else 'd'
    for k in (2,3):
        for P in itertools.combinations(Nb,k):
            B=basis_of(basis_of(G1[m0])+gens_P(P)); r=[a for a in range(p) if red(B,Trow[a])==0]
            if len(r)==3:
                key=''.join(sorted(kind(m) for m in P)); C[key]+=1
                if shown<6 and C[key]<=2: shown+=1; print(fm(m0),'|',' + '.join(fm(m) for m in P),'| kinds',key,'rows',r)
print(dict(C))
