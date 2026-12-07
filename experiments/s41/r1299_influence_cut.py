# Influence cut on small random monotone circuits (n = 9, N = 36 pair variables, p' = 1/2).
# Primitives: pair variables, degree thresholds [deg v >= 5], edge threshold [E >= 19], triangle-at-vertex [v in a triangle].
# Random gates: AND/OR of two random earlier nodes. Influence by sampling. Cut: local if I <= I0 (median influence of non-input nodes).
# Expansion from the output: a local node is a local leaf; a global primitive is a global leaf; a global AND/OR is expanded.
# Measures: (a) fraction of wires child -> parent along which influence decreases; (b) number of local leaves non-constant on subsets of K
# at random (W, K), |K| = 5; (c) LOCPAT remainder: E|R| and E[R] vs E|Tail| and E[Tail], v0 = 4, R = Tail(F) 1{some local leaf non-constant}.
import numpy as np, itertools, math, random
n=9; pairs=list(itertools.combinations(range(n),2)); N=len(pairs); idx={e:i for i,e in enumerate(pairs)}
inc=np.zeros((n,N),dtype=np.int64)
for i,(a,b) in enumerate(pairs): inc[a,i]=1; inc[b,i]=1
tris=[(idx[(a,b)],idx[(a,c)],idx[(b,c)],a,b,c) for a,b,c in itertools.combinations(range(n),3)]
def build(seed,G=40):
    r=random.Random(seed); nodes=[]
    for v in range(n): nodes.append(('deg',v))
    nodes.append(('edge',)); 
    for v in range(n): nodes.append(('tri',v))
    for e in r.sample(range(N),12): nodes.append(('var',e))
    P=len(nodes)
    for g in range(G): nodes.append((r.choice(['AND','OR']),r.randrange(len(nodes)),r.randrange(len(nodes))))
    return nodes,P
def evaluate(nodes,X):  # X: (B, N) bool
    deg=X.astype(np.int64)@inc.T; E=X.sum(1); vals=[]
    tv=np.zeros((X.shape[0],n),dtype=bool)
    for (i,j,k,a,b,c) in tris:
        t=X[:,i]&X[:,j]&X[:,k]; tv[:,a]|=t; tv[:,b]|=t; tv[:,c]|=t
    for nd in nodes:
        if nd[0]=='deg': vals.append(deg[:,nd[1]]>=5)
        elif nd[0]=='edge': vals.append(E>=19)
        elif nd[0]=='tri': vals.append(tv[:,nd[1]])
        elif nd[0]=='var': vals.append(X[:,nd[1]])
        elif nd[0]=='AND': vals.append(vals[nd[1]]&vals[nd[2]])
        else: vals.append(vals[nd[1]]|vals[nd[2]])
    return vals
rng=np.random.default_rng(1299)
summary=[]
for seed in range(6):
    nodes,P=build(seed); M=len(nodes)
    B=600; X=rng.random((B,N))<0.5
    I=np.zeros(M)
    for e in range(N):
        Xp=X.copy(); Xp[:,e]=True; Xm=X.copy(); Xm[:,e]=False
        vp=evaluate(nodes,Xp); vm=evaluate(nodes,Xm)
        for g in range(M): I[g]+=np.mean(vp[g]!=vm[g])
    I0=np.median(I[P:])
    wires=[(nd[1],g) for g,nd in enumerate(nodes) if nd[0] in ('AND','OR')]+[(nd[2],g) for g,nd in enumerate(nodes) if nd[0] in ('AND','OR')]
    dec=np.mean([I[g]<I[c]-1e-9 for c,g in wires])
    out=M-1
    loc_leaves=set(); glob_leaves=set(); stack=[out]; seen=set()
    while stack:
        g=stack.pop()
        if g in seen: continue
        seen.add(g)
        if I[g]<=I0: loc_leaves.add(g)
        elif nodes[g][0] in ('AND','OR'): stack+= [nodes[g][1],nodes[g][2]]
        else: glob_leaves.add(g)
    # (b),(c)
    v0=4; T=[]; Rr=[]; act=[]
    for s in range(1500):
        W=rng.random(N)<0.5; K=sorted(rng.choice(n,5,replace=False).tolist())
        subs=[frozenset(U) for j in range(6) for U in itertools.combinations(K,j)]
        Xs=np.array([W|np.isin(np.arange(N),[idx[e] for e in itertools.combinations(sorted(U),2)]) for U in subs])
        vals=evaluate(nodes,Xs); f={U:bool(vals[out][i]) for i,U in enumerate(subs)}
        nonc=sum(1 for g in loc_leaves if vals[g].min()!=vals[g].max()); act.append(nonc)
        t=f[frozenset(K)]*1.0
        for U in subs:
            j=len(U)
            if j<v0 and f[U]: t-=(-1)**(v0-1-j)*math.comb(5-j-1,v0-1-j)
        T.append(t); Rr.append(t if nonc>0 else 0.0)
    T=np.array(T); Rr=np.array(Rr); act=np.array(act)
    summary.append((seed,len(loc_leaves),len(glob_leaves),dec,act.mean(),np.mean(act>=2),T.mean(),np.abs(T).mean(),Rr.mean(),np.abs(Rr).mean(),I[out],I0))
for (seed,nl,ng,dec,am,a2,tm,ta,rm,ra,Io,I0) in summary:
    print(f"circuit {seed}: I(out)={Io:.3f} I0={I0:.3f} local leaves={nl} global leaves={ng} (a) frac wires with influence decrease={dec:.3f} "
          f"(b) mean active local leaves={am:.3f} Pr[>=2]={a2:.3f} (c) E[tail]={tm:.4f} E|tail|={ta:.4f} E[R]={rm:.4f} E|R|={ra:.4f}")
