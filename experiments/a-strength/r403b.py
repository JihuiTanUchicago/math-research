# r403.py (round 388): every share3 product with 3 rows: does it contain a 2-monomial sub-product (R054) with the same 3 rows?
import sys,itertools
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
def rows_of(P):
    B=basis_of(B0+gens_P(P)); return tuple(a for a in range(p) if red(B,Trow[a])==0)
n3=0; contained=0; hist={}
for m0 in reps:
    B0=basis_of(G1[m0])
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    for P in itertools.combinations(Nb,3):
        r=rows_of(P)
        if len(r)>=2:
            n3+=1
            if any(True for Q in itertools.chain(itertools.combinations(P,2),itertools.combinations(P,1)) if set(r)<=set(rows_of(Q))): contained+=1
print('p',p,'lambda',lam,'share3 products with >= 2 rows',n3,'of which a 2-monomial sub-product covers these rows:',contained,flush=True)
