# r424.py (round 408): P' = m0, P = k monomials all of the type of m0 sharing a variable with m0 (valid), exhaustive.
import sys,itertools
k=int(sys.argv[3]); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
hist={}
for m0 in reps:
    B0=basis_of(G1[m0]); T={v//p for v in m0}
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0) and {v//p for v in m}==T]
    for P in itertools.combinations(Nb,k):
        B=basis_of(B0+gens_P(P)); r=sum(1 for a in range(p) if red(B,Trow[a])==0)
        hist[r]=hist.get(r,0)+1
print('p',p,'lambda',lam,'P of the type of m0, |P| =',k,'rows histogram',dict(sorted(hist.items())))
