import itertools,subprocess,collections,time
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def run(name,nv,edges,d):
    t0=time.time(); ne=len(edges); n=ne+nv; X=lambda k:1<<k; U=lambda v:1<<(ne+v)
    T={X(k)|U(v)|U(w) for k,(v,w) in enumerate(edges)}
    nb={v:set() for v in range(nv)}
    for v,w in edges: nb[v].add(w); nb[w].add(v)
    eidx={frozenset(e):k for k,e in enumerate(edges)}
    def subst(g):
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
            g=ident[:]; g[k]^=U(z); gens.append(g)
    for v in range(nv):
        for w in range(nv):
            if w!=v and nb[v] and nb[v]-{w}<=nb[w]:
                g=ident[:]; g[ne+v]^=U(w)
                for y in nb[v]-{w}: g[eidx[frozenset((w,y))]]^=X(eidx[frozenset((v,y))])
                gens.append(g)
    for p in itertools.permutations(range(nv)):
        if all(frozenset((p[v],p[w])) in eidx for v,w in edges):
            g=ident[:]
            for v in range(nv): g[ne+v]=U(p[v])
            for k,(v,w) in enumerate(edges): g[k]=X(eidx[frozenset((p[v],p[w]))])
            gens.append(g)
    G=[g for g in gens if subst(g)==T]; assert len(G)==len(gens),(name,len(G),len(gens))
    out=subprocess.run(['sat/kind3',str(n),str(d),'1','0']+[str(m) for m in sorted(T)],capture_output=True,text=True).stdout
    kill={span([int(x) for x in l.split()]) for l in out.strip().split('\n') if l.strip()}
    def act(g,l):
        r=0
        for i in range(n):
            if l>>i&1: r^=g[i]
        return r
    coord=lambda K: len([1 for i in range(n) if (1<<i) in K])==d
    seen=set(); orbs=[]
    for K in kill:
        if K in seen: continue
        o={K}; fr=[K]
        while fr:
            K1=fr.pop()
            for g in G:
                K2=frozenset(act(g,l) for l in K1)
                if K2 not in o: o.add(K2); fr.append(K2)
        assert o<=kill; seen|=o; orbs.append(o)
    nm=lambda m:'+'.join(['x%d%d'%edges[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1])
    print('%-6s n=%d d=%d generators %d killers %d orbits %d'%(name,n,d,len(G),len(kill),len(orbs)),'%.0fs'%(time.time()-t0))
    for o in sorted(orbs,key=len,reverse=True):
        cs=[K for K in o if coord(K)]
        rep=cs[0] if cs else min(o,key=lambda K:sum(bin(x).count('1') for x in K))
        basis=[]
        for x in sorted(rep,key=lambda x:(bin(x).count('1'),x)):
            if x and len(span(basis+[x]))>len(span(basis)): basis.append(x)
        print('    orbit size %4d  coordinate killers in it: %2d  rep <%s>'%(len(o),len(cs),', '.join(nm(b) for b in basis)),flush=True)
tri=[(0,1),(1,2),(0,2)]
run('K3',3,tri,2); run('2K2',4,[(0,1),(2,3)],2); run('P4',4,[(0,1),(1,2),(2,3)],2); run('C4',4,[(0,1),(1,2),(2,3),(3,0)],2); run('paw',4,tri+[(2,3)],2)
run('diamond',4,tri+[(1,3),(2,3)],2); run('K3+K2',5,tri+[(3,4)],3); run('C5',5,[(i,(i+1)%5) for i in range(5)],3); run('K4',4,tri+[(0,3),(1,3),(2,3)],3)
