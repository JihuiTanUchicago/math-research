import sys,os,collections,time,json
MYARGV=sys.argv[:]; sys.argv=['r207.py']
exec(open('r207.py').read()); argv=MYARGV
def rank_add(basis,v):
    # basis: dict pivot->vec (ints over indexed 3-forms)
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: basis[h]=v; return True
    return False
def passes(inst,ne,nvu):
    N,slots,T=inst; Kv=[ne+j for j in range(4)]; Km=sum(1<<v for v in Kv); Wv=[v for v in range(ne+4,N)]; Wm=sum(1<<v for v in Wv); Xm=(1<<ne)-1
    Abar=[set(),set()]; beta=collections.defaultdict(lambda:[set(),set()])
    for mono in T:
        x=(mono&Xm).bit_length()-1; u=mono&~Xm
        if u&Wm==u:
            if x>1: return None
            Abar[x].add(u)
        else:
            for k in (0,1):
                if u>>(ne+k)&1:
                    rest=u&~(1<<(ne+k))
                    if rest&Wm==rest and rest: beta[x][k].add(rest)
    def theta(x):
        R=set()
        for k in (0,1): R^=pm(Abar[k],beta[x][k])
        return R
    for x in range(2,ne):
        if theta(x): return False
    idx={}
    def enc(P):
        v=0
        for mo in P: v|=1<<idx.setdefault(mo,len(idx))
        return v
    basis={}
    for k in (0,1):
        for wv in Wv: rank_add(basis,enc(pm(Abar[k],{1<<wv})))
    for x in (0,1):
        if rank_add(dict(basis),enc(theta(x))): return False
    return True
if argv[1]=='control':
    edges=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(6,7),(7,8)]; nv=9; ne=8
    S=span([1,8,64,256]); kb=basis_of(S,nv); NB=complete(kb,nv); inv=invert(NB,nv)
    uform=[{1<<(ne+j) for j in range(nv) if inv[v]>>j&1} for v in range(nv)]
    Q=[pm(uform[v],uform[w]) for v,w in edges]; dead=sum(1<<(ne+j) for j in range(4)); cols=collections.defaultdict(int)
    for e,q in enumerate(Q):
        for mo in q:
            if not mo&dead: cols[mo]^=1<<e
    ab=basis_of(span(list(cols.values())),ne)
    I=list(insts(Q,ab,ne,nv)); P=[i for i in I if passes(i,ne,nv)]
    res=batch(P,'r208c',3); print('control: arrangements passing',len(P),'of',len(I),'| SAT among passing',res.count('s SATISFIABLE'))
if argv[1]=='scan':
    nv=7; edges=[(i,(i+1)%7) for i in range(7)]; ne=7; w=int(argv[2]); t0=time.time()
    K2=[k for k in json.load(open('r207_C7_killers.json')) if k[3]==2]; st=collections.Counter(); npass=0; ntot=0; hits=[]
    for i,(Sm,Q,ab,r) in enumerate(K2):
        if i%2!=w: continue
        Q=[set(q) for q in Q]; I=list(insts(Q,ab,ne,nv)); P=[x for x in I if passes(x,ne,nv)]; ntot+=len(I); npass+=len(P)
        if P:
            res=batch(P,'r208_%d'%os.getpid(),3); st.update(res)
            if 's SATISFIABLE' in res: hits.append(i)
    print('C7 worker',w,'reps',len(K2[w::2]),'arrangements',ntot,'passing Lemma Y',npass,dict(st),'hits',hits,'%.0fs'%(time.time()-t0),flush=True)
