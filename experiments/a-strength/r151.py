import itertools,subprocess,collections,time
t0=time.time()
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
nv=5; edges=[(i,(i+1)%5) for i in range(5)]; ne=5; n=10; X=lambda k:1<<k; U=lambda v:1<<(ne+v)
T={X(k)|U(v)|U(w) for k,(v,w) in enumerate(edges)}
nm=lambda m:'+'.join(['x%d%d'%edges[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1]) or '0'
# Lie stabiliser, explicit
idx={}; cols=[]
for i in range(n):
    for j in range(n):
        v=0
        for t in T:
            if t>>i&1:
                u=t^(1<<i)
                if not u>>j&1: v^=1<<idx.setdefault(u|(1<<j),len(idx))
        cols.append(v)
piv={}; ker=[]
for k,v in enumerate(cols):
    c=1<<k
    while v:
        h=v.bit_length()-1
        if h in piv: v^=piv[h][0]; c^=piv[h][1]
        else: piv[h]=[v,c]; break
    if not v: ker.append(c)
print('Lie stabiliser dim',len(ker))
known=[1<<(k*n+ne+z) for k,(v,w) in enumerate(edges) for z in (v,w)]
for wv in range(5):   # diagonal: weight 1 on u_wv and on the two incident edges
    c=1<<((ne+wv)*n+ne+wv)
    for k,e in enumerate(edges):
        if wv in e: c|=1<<(k*n+k)
    known.append(c)
print('span of known Lie elements (x-shift derivations + diagonal gradings):',rk(known),'| inside stabiliser:',rk(ker+known)==len(ker))
extra=[]; cur=list(known)
for c in ker:
    if rk(cur+[c])>rk(cur): cur.append(c); extra.append(c)
for c in extra:
    ent=[(i,j) for i in range(n) for j in range(n) if c>>(i*n+j)&1]
    print('  extra Lie element:',', '.join('%s->%s'%(nm(1<<i),nm(1<<j)) for i,j in ent))
# orbits of 4-dim killers
ident=[1<<i for i in range(n)]; G=[]
for k,(v,w) in enumerate(edges):
    for z in (v,w):
        g=ident[:]; g[k]^=U(z); G.append(g)
for r in range(5):
    for s in (1,-1):
        p=[(s*v+r)%5 for v in range(5)]; g=ident[:]
        for v in range(5): g[ne+v]=U(p[v])
        for k,(v,w) in enumerate(edges): g[k]=X(edges.index(tuple(sorted((p[v],p[w]))) if tuple(sorted((p[v],p[w]))) in edges else (max(p[v],p[w]),min(p[v],p[w]))))
        G.append(g)
out=subprocess.run(['sat/kind3','10','4','1','0']+[str(m) for m in sorted(T)],capture_output=True,text=True).stdout
kill={span([int(x) for x in l.split()]) for l in out.strip().split('\n') if l.strip()}
print('4-dim killers',len(kill),'%.0fs'%(time.time()-t0),flush=True)
M=set()
for k,(v,w) in enumerate(edges):
    for a in (0,U(v),U(w),U(v)|U(w)): M.add(X(k)|a)
    M.add(U(v)|U(w))
for v in range(5): M.add(U(v))
def act(g,l):
    r=0
    for i in range(n):
        if l>>i&1: r^=g[i]
    return r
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
mono=lambda K: len(span([x for x in K if x in M]))==16
res=collections.Counter(); bad=[]
for o in orbs:
    m=sum(1 for K in o if mono(K)); res[(len(o),m>0)]+=1
    if not m: bad.append(o)
print('orbits',len(orbs),'| (size, has monomial killer): count',dict(sorted(res.items())))
print('orbits without a monomial killer:',len(bad),'containing',sum(len(o) for o in bad),'killers')
for o in bad[:6]:
    K=min(o,key=lambda K:sum(bin(x).count('1') for x in K)); basis=[]
    for x in sorted(K,key=lambda x:(bin(x).count('1'),x)):
        if x and len(span(basis+[x]))>len(span(basis)): basis.append(x)
    print('   size',len(o),'rep <'+', '.join(nm(b) for b in basis)+'>')
