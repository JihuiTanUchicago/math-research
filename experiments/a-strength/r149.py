import itertools
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def run(name,nv,edges):
    ne=len(edges); n=ne+nv; X=lambda k:1<<k; U=lambda v:1<<(ne+v)
    T={X(k)|U(v)|U(w) for k,(v,w) in enumerate(edges)}
    nb={v:set() for v in range(nv)}
    for v,w in edges: nb[v].add(w); nb[w].add(v)
    eidx={frozenset(e):k for k,e in enumerate(edges)}
    def subst(g):   # g: list of masks, image of each variable; returns image of T
        R=set()
        for t in T:
            P={0}
            for i in range(n):
                if t>>i&1: P=pm(P,{1<<j for j in range(n) if g[i]>>j&1})
            R^=P
        return R
    ident=[1<<i for i in range(n)]; gens=[]
    for k,(v,w) in enumerate(edges):
        for z in (v,w):
            g=ident[:]; g[k]^=U(z); gens.append(('x-shift',g))
    for v in range(nv):
        for w in nb[v]:
            if nb[v]-{w}<=nb[w]:
                g=ident[:]; g[ne+v]^=U(w)
                for y in nb[v]-{w}: g[eidx[frozenset((w,y))]]^=X(eidx[frozenset((v,y))])
                gens.append(('domination shear',g))
    for p in itertools.permutations(range(nv)):
        if all(frozenset((p[v],p[w])) in eidx for v,w in edges):
            g=ident[:]
            for v in range(nv): g[ne+v]=U(p[v])
            for k,(v,w) in enumerate(edges): g[k]=X(eidx[frozenset((p[v],p[w]))])
            gens.append(('automorphism',g))
    ok=[(t,g) for t,g in gens if subst(g)==T]
    import collections
    print(name,'generators proposed',collections.Counter(t for t,g in gens),'fixing T:',collections.Counter(t for t,g in ok))
    def actform(g,l):  # form l (mask over variables) -> l(g x)
        r=0
        for i in range(n):
            if l>>i&1: r^=g[i]
        return r
    def span(B):
        S={0}
        for b in B: S|={s^b for s in S}
        return frozenset(S)
    return n,T,[g for t,g in ok],actform,span,X,U
n,T,G,act,span,X,U=run('K3',3,[(0,1),(1,2),(0,2)])
# coordinate decomposable killers: <x_e, u_v> with v opposite to e
seeds=[span([X(1),U(0)]),span([X(2),U(1)]),span([X(0),U(2)])]
orb=set(seeds); fr=list(seeds)
while fr:
    K=fr.pop()
    for g in G:
        K2=frozenset(act(g,l) for l in K)
        if K2 not in orb: orb.add(K2); fr.append(K2)
print('K3: orbit of the 3 coordinate killers <x_e, u_opposite> under the group generated:',len(orb),'(decomposable killers found in round 147: 28)')
# all killers orbit structure
subs=set()
for a in range(1,64):
    for b in range(a+1,64): subs.add(frozenset({0,a,b,a^b}))
kill=[s for s in subs if not pm(pm(T,{1<<j for j in range(6) if sorted(s)[1]>>j&1}),{1<<j for j in range(6) if sorted(s)[2]>>j&1})]
rest=set(kill)-orb; print('killers',len(kill),'not in that orbit:',len(rest))
seen=set(); sizes=[]
for K in rest:
    if K in seen: continue
    o={K}; fr=[K]
    while fr:
        K1=fr.pop()
        for g in G:
            K2=frozenset(act(g,l) for l in K1)
            if K2 not in o: o.add(K2); fr.append(K2)
    seen|=o; sizes.append(len(o))
print('orbit sizes of the remaining (barren) killers:',sizes)
run('C4',4,[(0,1),(1,2),(2,3),(3,0)]); run('C5',5,[(i,(i+1)%5) for i in range(5)]); run('P4',4,[(0,1),(1,2),(2,3)])
