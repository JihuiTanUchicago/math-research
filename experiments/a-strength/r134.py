import itertools,random,collections,time,sys,subprocess,json
exec(open('r133.py').read().split("tab=collections.defaultdict")[0]); rng=random.Random(134); t0=time.time()
E3=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3)]
def nullbasis(rows,nu=72):
    piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    hs=sorted(piv)
    for h in hs:
        for g in hs:
            if g!=h and piv[g]>>h&1: piv[g]^=piv[h]
    out=[]
    for f in range(nu):
        if f in piv: continue
        v=1<<f
        for h in hs:
            if piv[h]>>f&1: v|=1<<h
        out.append(v)
    return out
def dec(v): return {allq[u] for u in range(36) if v>>u&1},{allq[u] for u in range(36) if v>>(36+u)&1}
def enc(B1,B2): return sum(1<<allq.index(q) for q in B1)|sum(1<<(36+allq.index(q)) for q in B2)
def ANN3(C):
    rows=[]
    for m in E3:
        v=0
        for t in C:
            if not t&m: v^=1<<(t|m)
        rows.append(v)
    return 84-rk(rows)
def stab(C):
    T=[]
    for i in range(9):
        for j in range(9):
            v=0
            for t in C:
                if t>>i&1:
                    u=t^(1<<i)
                    if not u>>j&1: v^=1<<(u|(1<<j))
            T.append(v)
    return 81-rk(T)
def dspan(C):
    D=[]
    for i in range(9):
        v=0
        for t in C:
            if t>>i&1: v^=1<<(t^(1<<i))
        D.append(v)
    return rk(D)
def lam(C):
    for k in (2,3):
        if subprocess.run(['sat/kind','9',str(k)]+[str(m) for m in sorted(C)],capture_output=True,text=True).stdout.strip(): return k
    return 4
tab=collections.Counter(); bad=[]; nex=0; shown=False; saved=[]
while time.time()-t0<195:
    k1,k2=rng.randint(3,4),rng.randint(3,4); sh=rng.randint(0,6)
    F1=[lf() for _ in range(2*k1)]; F2=[lf() for _ in range(2*k2)]
    for p in rng.sample(range(2*k2),min(sh,2*k2)): F2[p]=rng.choice(F1)
    A1=set(); A2=set()
    for i in range(k1): A1^=pm(F1[2*i],F1[2*i+1])
    for i in range(k2): A2^=pm(F2[2*i],F2[2*i+1])
    if not A1 or not A2 or A1==A2: continue
    key=tuple(sorted((arank(A1),arank(A2))))+(arank(A1^A2),)
    if key not in ((8,8,8),(6,8,8),(8,8,6),(6,6,8)): continue
    r1=cols(A1,0); r2=cols(A2,36); comb=collections.defaultdict(int)
    for m,v in r1.items(): comb[m]^=v
    for m,v in r2.items(): comb[m]^=v
    N=nullbasis(list(comb.values())); N0=nullbasis(list(r1.values())+list(r2.values()))
    triv=N0+[enc(A2,A1)]; rt=rk(triv)
    if len(N)<=rt: continue
    ex=next(v for v in N if rk(triv+[v])>rt)
    for b in triv:
        if rng.random()<0.5: ex^=b
    B1,B2=dec(ex); assert not pm(A1,B1)^pm(A2,B2)
    if not shown and key==(8,8,8):
        shown=True; print('exotic (8,8,8) example: ranks B1,B2,B1+B2,A1+B2,A2+B1,A1+B1,A2+B2 =',[arank(x) for x in (B1,B2,B1^B2,A1^B2,A2^B1,A1^B1,A2^B2)],' A1B1 nonzero:',bool(pm(A1,B1)),flush=True)
    for tw in (0,1):
        if tw==0: L=[{1},{2},{4},{8}]
        else:
            while True:
                L=[lf() for _ in range(4)]
                if rk([next(iter([sum(l)])) for l in L])==4: break
        C=pm(L[0],B1)^pm(L[1],A1)^pm(L[2],B2)^pm(L[3],A2)
        if not C or dspan(C)<9: continue
        la=lam(C); s=stab(C); a=ANN3(C); tab[(key,la,s,a)]+=1; nex+=1
        if la==4: saved.append(sorted(C))
        if s<=1 or a==4: bad.append({'C':sorted(C),'A1':sorted(A1),'B1':sorted(B1),'A2':sorted(A2),'B2':sorted(B2),'L':[sorted(l) for l in L],'stab':s,'ann3':a,'lam':la}); print('*** counterexample candidate: type',key,'lambda',la,'stab',s,'ann3',a,flush=True)
print('examples',nex); 
for k in sorted(tab): print(' type %s lambda %d stab %d ann3 %d : %d'%(k+(tab[k],)))
json.dump(bad,open('r134_bad.json','w')); json.dump(saved,open('r134_lam4.json','w'))
