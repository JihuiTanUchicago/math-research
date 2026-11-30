# r402.py (round 388): share3 configurations only (all three monomials of P share a variable with m0), max rows.
import sys,itertools,time
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
hist={}; t0=time.time()
for m0 in reps:
    B0=basis_of(G1[m0])
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    for P in itertools.combinations(Nb,3):
        B=basis_of(B0+gens_P(P))
        r=sum(1 for a in range(p) if red(B,Trow[a])==0)
        hist[r]=hist.get(r,0)+1
print('p',p,'lambda',lam,'share3 configurations',sum(hist.values()),'rows histogram',dict(sorted(hist.items())),'| %.0fs'%(time.time()-t0),flush=True)
