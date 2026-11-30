import sys,os,collections,time,json
MYARGV=sys.argv[:]; sys.argv=['r207.py']
exec(open('r207.py').read())
nv=7; edges=[(i,(i+1)%7) for i in range(7)]; ne=7; w=int(MYARGV[1]); t0=time.time()
K1=[k for k in json.load(open('r207_C7_killers.json')) if k[3]==1]
Kv=[ne+j for j in range(4)]; Wm=sum(1<<v for v in range(ne+4,ne+nv)); Xm=(1<<ne)-1
def build(Q,yb):
    XB=complete(yb,ne); xinv=invert(XB,ne); T=set()
    for e in range(ne):
        xf={1<<j for j in range(ne) if xinv[e]>>j&1}
        T^=pm(xf,Q[e])
    return XB,T
st=collections.Counter(); cnt=collections.Counter(); hits=[]
for i,(Sm,Q,ab,r) in enumerate(K1):
    if i%2!=w: continue
    Q=[set(q) for q in Q]; XB,T0=build(Q,ab); F={0,ab[0]}; byY=collections.defaultdict(list); free=[]
    for arr in ARR:
        rows=inv4(list(arr)); T=subst(T0,Kv,rows)
        A0=set(); beta=collections.defaultdict(set)
        for mono in T:
            x=(mono&Xm).bit_length()-1; u=mono&~Xm
            if u&Wm==u: assert x==0; A0.add(u)
            elif u>>ne&1:
                rest=u&~(1<<ne)
                if rest and rest&Wm==rest: beta[x].add(rest)
        n=0
        for x in range(1,ne):
            if pm(A0,beta[x]): n^=XB[x]
        if n in F: free.append(rows); cnt['n in F']+=1
        else: byY[n if n<(n^ab[0]) else n^ab[0]].append(rows); cnt['Y determined']+=1
    pend=[]
    for n,rl in byY.items():
        XB2,T2=build(Q,[ab[0],n])
        for rows in rl: pend.append((ne+nv,[Kv[0],0,Kv[1],1,Kv[2],Kv[3]],subst(T2,Kv,rows)))
    for j in range(0,len(pend),1000):
        res=batch(pend[j:j+1000],'r209_%d'%os.getpid(),3); st.update(res)
        if 's SATISFIABLE' in res: hits.append(i)
print('C7 rank 1 worker',w,'reps',len(K1[w::2]),dict(cnt),dict(st),'hits',hits,'%.0fs'%(time.time()-t0),flush=True)
