# Round 1483: van der Corput for the self-correlation: (E_X[(-1)^P G])^2 = E_h E_(x ~ mu_h)[(-1)^(D_h P(x)) G(x) G(x+h)],
# h iid Bernoulli(2p(1-p)), mu_h uniform on supp h and Bernoulli(p~) elsewhere; bound by E_h |E_(mu_h)[...]|. Exact on K_6 (N = 15).
import numpy as np, itertools, math, sys, io, contextlib, random, time
p=math.exp(-2); ph=2*p*(1-p); pt=p*p/(p*p+(1-p)**2); n=6
E=list(itertools.combinations(range(n),2)); N=len(E); idx={e:i for i,e in enumerate(E)}
I=np.arange(1<<N); X=((I[:,None]>>np.arange(N))&1).astype(np.int8); pop=X.sum(1)
mu=p**pop*(1-p)**(N-pop)
def val(mons,Z): return (sum(Z[:,a]&Z[:,b]&Z[:,c] for a,b,c in mons)%2).astype(np.int8)
def G_of(mons,k):
    P0=val(mons,X); G=np.zeros(len(X)); Ks=list(itertools.combinations(range(n),k))
    for K in Ks:
        m=np.zeros(N,np.int8)
        for e in itertools.combinations(K,2): m[idx[e]]=1
        G+=(1-2*(val(mons,X|m)^P0))/len(Ks)
    return P0,G-1
def run(name,mons,k):
    t0=time.time(); P0,G=G_of(mons,k); s=1-2*P0.astype(float); corr=float(np.dot(mu,s*G)); lhs=corr*corr
    ident=0.0; bound=0.0
    for hm in range(1<<N):
        hp=pop[hm]; wh=ph**hp*(1-ph)**(N-hp)
        off=pop[I & ~hm & ((1<<N)-1)]; offzero=(N-hp)-off
        muh=(0.5**hp)*pt**off*(1-pt)**offzero
        xh=I^hm; inner=float(np.dot(muh,s*s[xh]*G*G[xh]))
        ident+=wh*inner; bound+=wh*abs(inner)
    print(f"{name}, k={k}: adv = |E_X[(-1)^P G]|/2 = {abs(corr)/2:.4f}; (E_X[(-1)^P G])^2 = {lhs:.6f}; vdC identity = {ident:.6f}; bound E_h|.| = {bound:.6f}  ({time.time()-t0:.0f}s)")
tri=[(idx[(a,b)],idx[(a,c)],idx[(b,c)]) for a,b,c in itertools.combinations(range(n),3)]
rng=np.random.default_rng(1483); rnd=list({tuple(sorted(rng.choice(N,3,replace=False))) for _ in range(20)})
for k in (3,4): run("triangle parity",tri,k)
run("random 20 edge-triples",rnd,4)
