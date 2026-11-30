# r401.py (round 388): |P| = 3 single products (configurations of r399): list multi-row ones by type pattern and sharing pattern.
import sys,itertools
from collections import Counter
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
G='yzw'
def nm(v): return G[v//p]+str(v%p)
def ty(m): return ''.join(sorted(G[v//p] for v in m))
C=Counter(); ex={}
for m0 in reps:
    B0=basis_of(G1[m0])
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    far={}
    for m in cross:
        if m!=m0 and not set(m)&set(m0): far.setdefault(canon(m+m0),[]).append(m)
    pairs=[(a,b) for L in far.values() for a,b in itertools.combinations(L,2)]
    for kind,configs in (('share3',itertools.combinations(Nb,3)),('share1+pair',((m1,a,b) for m1 in Nb for a,b in pairs))):
        for P in configs:
            B=basis_of(B0+gens_P(P))
            rows=[a for a in range(p) if red(B,Trow[a])==0]
            if len(rows)>=2:
                # does a sub-sum of P (size <= 2, valid) already give the same rows?
                key=(kind,ty(m0),tuple(sorted(ty(m) for m in P)),len(rows))
                C[key]+=1; ex.setdefault(key,[]).append((' '.join(map(nm,m0)),[' '.join(map(nm,m)) for m in P],rows))
for k,v in sorted(C.items()): print(k,v,ex[k][:2],flush=True)
