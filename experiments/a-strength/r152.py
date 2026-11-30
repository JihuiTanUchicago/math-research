import itertools,subprocess,collections,time
t0=time.time()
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
nv=5; edges=[(i,(i+1)%5) for i in range(5)]; ne=5; n=10; X=lambda k:1<<k; U=lambda v:1<<(ne+v)
ek={frozenset(e):k for k,e in enumerate(edges)}
T={X(k)|U(v)|U(w) for k,(v,w) in enumerate(edges)}
nm=lambda m:'+'.join(['x%d%d'%edges[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1]) or '0'
def subst(g):
    R=set()
    for t in T:
        P={0}
        for i in range(n):
            if t>>i&1: P=pm(P,{1<<j for j in range(n) if g[i]>>j&1})
        R^=P
    return R
ident=[1<<i for i in range(n)]; G=[]
for k,(v,w) in enumerate(edges):
    for z in (v,w):
        g=ident[:]; g[k]^=U(z); G.append(g)
for w in range(5):
    v,y=(w-1)%5,(w+1)%5; g=ident[:]; g[ek[frozenset((v,w))]]^=U(y); g[ek[frozenset((w,y))]]^=U(v); G.append(g)
for r in range(5):
    for s in (1,-1):
        p=[(s*v+r)%5 for v in range(5)]; g=ident[:]
        for v in range(5): g[ne+v]=U(p[v])
        for k,(v,w) in enumerate(edges): g[k]=X(ek[frozenset((p[v],p[w]))])
        G.append(g)
assert all(subst(g)==T for g in G); print('generators',len(G),'all fix T')
def act(g,l):
    r=0
    for i in range(n):
        if l>>i&1: r^=g[i]
    return r
def killers(d):
    out=subprocess.run(['sat/kind3','10',str(d),'1','0']+[str(m) for m in sorted(T)],capture_output=True,text=True).stdout
    return {span([int(x) for x in l.split()]) for l in out.strip().split('\n') if l.strip()}
def orbits(S):
    seen=set(); orbs=[]
    for K in S:
        if K in seen: continue
        o={K}; fr=[K]
        while fr:
            K1=fr.pop()
            for g in G:
                K2=frozenset(act(g,l) for l in K1)
                if K2 not in o: o.add(K2); fr.append(K2)
        seen|=o; orbs.append(o)
    return orbs
M=set()
for k,(v,w) in enumerate(edges):
    for a in (0,U(v),U(w),U(v)|U(w)): M.add(X(k)|a)
    M.add(U(v)|U(w))
for v in range(5): M.add(U(v))
def basis(K):
    b=[]
    for x in sorted(K,key=lambda x:(x not in M,bin(x).count('1'),x)):
        if x and len(span(b+[x]))>len(span(b)): b.append(x)
    return b
mono=lambda K,d: len(span([x for x in K if x in M]))==1<<d
k3=killers(3); o3=orbits(k3); print('dim 3: killers',len(k3),'orbit sizes',sorted(len(o) for o in o3),'monomial in each:',[sum(mono(K,3) for K in o) for o in o3])
k4=killers(4)
def sub3(K):
    els=[x for x in K if x]
    return {span(c) for c in itertools.combinations(els,3) if len(span(c))==8}
prim=[K for K in k4 if not (sub3(K)&k3)]
print('dim 4: killers',len(k4),'primitive (no 3-dim sub-killer):',len(prim),'%.0fs'%(time.time()-t0),flush=True)
o4=orbits(prim); print('primitive orbits:',len(o4),'sizes',sorted(len(o) for o in o4))
for o in sorted(o4,key=len):
    ms=[K for K in o if mono(K,4)]
    K=ms[0] if ms else min(o,key=lambda K:sum(bin(x).count('1') for x in K))
    print('  size %4d monomial killers %3d  rep <%s>'%(len(o),len(ms),', '.join(nm(b) for b in basis(K))))
