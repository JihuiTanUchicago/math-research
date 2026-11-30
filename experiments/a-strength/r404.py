# r404.py (round 389): share3 max rows by kind counts (alpha=(u0,v), beta=(u,v0), gamma=(u0,w), delta=(v0,w)), m0=(u0,v0).
import sys,itertools
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
mx={}
for m0 in reps:
    B0=basis_of(G1[m0]); u0,v0=m0; U,V=u0//p,v0//p
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    def kind(m):
        gs={x//p for x in m}
        if gs=={U,V}: return 'a' if u0 in m else 'b'
        return 'g' if u0 in m else 'd'
    for P in itertools.combinations(Nb,3):
        B=basis_of(B0+gens_P(P)); r=sum(1 for a in range(p) if red(B,Trow[a])==0)
        k=tuple(sorted(kind(m) for m in P)); mx[k]=max(mx.get(k,0),r)
print('p',p,'lambda',lam,' '.join(''.join(k)+':'+str(v) for k,v in sorted(mx.items())),flush=True)
