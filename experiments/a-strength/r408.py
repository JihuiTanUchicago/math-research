# r408.py (round 392): one product, P' = m0, P = k cross monomials all sharing a variable with m0 (always valid), exhaustive.
# usage: python3 r408.py p lam k
import sys,itertools,time
k=int(sys.argv[3])
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
hist={}; best=(0,None); t0=time.time()
for m0 in reps:
    B0=basis_of(G1[m0])
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    for P in itertools.combinations(Nb,k):
        B=basis_of(B0+gens_P(P)); r=sum(1 for a in range(p) if red(B,Trow[a])==0)
        hist[r]=hist.get(r,0)+1
        if r>best[0]: best=(r,(m0,P))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,'share-only |P| =',k,'configurations',sum(hist.values()),'rows histogram',dict(sorted(hist.items())),"| best",best[0],"P' =",fm(best[1][0]),'P =',' + '.join(fm(m) for m in best[1][1]),'| %.0fs'%(time.time()-t0),flush=True)
