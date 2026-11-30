# r399.py (round 386): exhaustive single orbit product with P' = m0 (up to translation and scaling) and P = THREE cross
# monomials, all configurations satisfying Tr(P m0) = 0: (a) all three share a variable with m0, or (b) one shares and
# the other two do not but have the same quartic class [m m0].  usage: python3 r399.py p lam
import sys,time,itertools
exec(open('r398.py').read().split("hist={}; t0=time.time(); best=(0,None)")[0].replace("p,lam=int(sys.argv[1]),int(sys.argv[2])","p,lam=int(sys.argv[1]),int(sys.argv[2])"))
def gens_P(P):
    gs=[]
    for t in range(n):
        v=0
        for m in P:
            if t not in m: v^=1<<oid((t,)+m)
        if v: gs.append(v)
    return gs
hist={}; best=(0,None); t0=time.time()
for m0 in reps:
    B0=basis_of(G1[m0])
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    far={}
    for m in cross:
        if m!=m0 and not set(m)&set(m0): far.setdefault(canon(m+m0),[]).append(m)
    pairs=[(a,b) for L in far.values() for a,b in itertools.combinations(L,2)]
    configs=itertools.chain(itertools.combinations(Nb,3),((m1,a,b) for m1 in Nb for a,b in pairs))
    for P in configs:
        B=basis_of(B0+gens_P(P))
        r=sum(1 for a in range(p) if red(B,Trow[a])==0)
        hist[r]=hist.get(r,0)+1
        if r>best[0]: best=(r,(m0,P))
nm=lambda i:'yzw'[i//p]+str(i%p); fm=lambda m:nm(m[0])+nm(m[1])
print('p',p,'lambda',lam,'|P| = 3 configurations',sum(hist.values()),'rows histogram',dict(sorted(hist.items())),'| best',best[0],"P' =",fm(best[1][0]),'P =',' + '.join(fm(m) for m in best[1][1]),'| %.0fs'%(time.time()-t0),flush=True)
