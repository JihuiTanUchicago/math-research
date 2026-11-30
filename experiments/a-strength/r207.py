import sys,os,collections,time,itertools,json
argv=sys.argv[:]
sys.argv=['r192.py','prism','none']
exec(open('r192.py').read())
def subst(T,vars_,rows):
    img={vars_[j]:{1<<vars_[k] for k in rows[j]} for j in range(len(vars_))}; vm=sum(1<<v for v in vars_); R=set()
    for mono in T:
        P={mono&~vm}
        for v in vars_:
            if mono>>v&1: P=pm(P,img[v])
        R^=P
    return sorted(R)
def inv4(B):   # B: 4 masks (rows) over 4 columns; return rows of inverse as lists
    rows=[(B[i],1<<i) for i in range(4)]; M=[list(r) for r in rows]
    for c in range(4):
        p=next(i for i in range(c,4) if M[i][0]>>c&1); M[c],M[p]=M[p],M[c]
        for i in range(4):
            if i!=c and M[i][0]>>c&1: M[i][0]^=M[c][0]; M[i][1]^=M[c][1]
    # now M[i][1] = row i of B^{-1} in the sense: e_i = sum_{k in M[i][1]} B[k]
    return [[k for k in range(4) if M[i][1]>>k&1] for i in range(4)]
def arrangements():
    out=[]
    vecs=range(1,16)
    for L1 in vecs:
        for L2 in vecs:
            if L2==L1: continue
            K1={0,L1,L2,L1^L2}; seen=set()
            for l in vecs:
                if l in K1: continue
                for m in vecs:
                    if m in K1 or m==l or (l^m) in K1: continue
                    M=frozenset({l,m,l^m})
                    if M in seen: continue
                    seen.add(M); out.append((L1,L2,l,m))
    return out
ARR=arrangements()
def killers(nv,edges,auts=None):
    ne=len(edges); out=[]; seen=set(); cnt=collections.Counter()
    for d,S in subspaces(nv):
        if d!=4: continue
        kb=basis_of(S,nv); NB=complete(kb,nv); inv=invert(NB,nv)
        uform=[{1<<(ne+j) for j in range(nv) if inv[v]>>j&1} for v in range(nv)]
        Q=[pm(uform[v],uform[w]) for v,w in edges]; dead=sum(1<<(ne+j) for j in range(4)); cols=collections.defaultdict(int)
        for e,q in enumerate(Q):
            for mo in q:
                if not mo&dead: cols[mo]^=1<<e
        F=span(list(cols.values())) if cols else frozenset({0}); ab=basis_of(F,ne); r=len(ab)
        if r>2: continue
        cnt[r]+=1
        if auts:
            key=min(tuple(sorted(sum(1<<s[v] for v in range(nv) if x>>v&1) for x in S)) for s in auts)
            if key in seen: continue
            seen.add(key)
        out.append((sorted(S)[1:],Q,ab,r))
    return out,cnt
def insts(Q,ab,ne,nv):
    XB=complete(ab,ne); xinv=invert(XB,ne); T=set()
    for e in range(ne):
        xf={1<<j for j in range(ne) if xinv[e]>>j&1}
        T^=pm(xf,Q[e])
    uv=[ne+j for j in range(4)]
    for (L1,L2,l,m) in ARR:
        rows=inv4([L1,L2,l,m])     # U_j = sum_{k in rows[j]} N_k
        yield (ne+nv,[uv[0],0,uv[1],1,uv[2],uv[3]],subst(T,uv,rows))
if __name__=='__main__' and len(argv)>1:
    mode=argv[1]
    if mode=='control':
        # K3 (0,1,2) + K3 (3,4,5) + P3 (6-7-8): blocks: (a u0 + u1u2)(a x12 + ..), (a u3 + u4u5)(a x45 + ..), UU pair (u6, u8) covering 6-7, 7-8
        edges=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(6,7),(7,8)]; nv=9; ne=8; t0=time.time()
        target=span([1,8,64,256])
        K,cnt=killers.__wrapped__(nv,edges) if hasattr(killers,'__wrapped__') else (None,None)
    if mode=='scan':
        nv=7; edges=[(i,(i+1)%7) for i in range(7)]; ne=7
        auts=[tuple((sg*i+t)%7 for i in range(7)) for sg in (1,-1) for t in range(7)]
        w=int(argv[2]); budget=float(argv[3]); start=int(argv[4]); t0=time.time()
        fn='r207_C7_killers.json'
        if not os.path.exists(fn):
            K,cnt=killers(nv,edges,auts); json.dump([[k[0],[sorted(q) for q in k[1]],k[2],k[3]] for k in K],open(fn,'w')); print('C7 dim-4 K_U by forced rank',dict(cnt),'orbit reps',len(K),dict(collections.Counter(k[3] for k in K)),flush=True)
        K=json.load(open(fn)); st=collections.Counter(); i=start; done=0; hits=[]
        K2=[k for k in K if k[3]==2]
        while i<len(K2) and time.time()-t0<budget:
            if i%2==w:
                Sm,Q,ab,r=K2[i]; Q=[set(q) for q in Q]
                res=batch(list(insts(Q,ab,ne,nv)),'r207_%d'%os.getpid(),3); st.update(res); done+=1
                if 's SATISFIABLE' in res: hits.append((i,res.index('s SATISFIABLE')))
            i+=1
        print('C7 (4,2) worker',w,'rank-2 reps',len(K2),'arrangements each',len(ARR),'| next index',i,'done',done,dict(st),'hits',hits[:3],'%.0fs'%(time.time()-t0),flush=True)
