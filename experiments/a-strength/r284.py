import sys,json,time,os,collections,subprocess,random,itertools
MYARGV=list(sys.argv)
exec(open('r251.py').read().split("k3=collections.Counter()")[0])
exec("def conv"+open('r246.py').read().split("def conv")[1].split("def solve_aff")[0])
v=lambda *a: sum(1<<i for i in a)
K1=[v(5),v(7)]; A1=[v(3),v(8),v(9)]
T1c=conv(T0,n,K1+A1); assert {t for t in T1c if not t&3}=={0b11100}
def rk(vs):
    b={}; r=0
    for x in vs:
        while x:
            h=x.bit_length()-1
            if h in b: x^=b[h]
            else: b[h]=x; r+=1; break
    return r
def essbasis(K):
    NB=complete(list(K),n); T=conv(T0,n,list(K)); F=[t for t in T if not t&7]; vecs=[]
    for i in range(3,10):
        for j in range(i+1,10):
            x=0
            for t in F:
                if t>>i&1 and t>>j&1:
                    k=(t&~((1<<i)|(1<<j))).bit_length()-1; x^=NB[k]
            if x: vecs.append(x)
    b=[]
    for x in vecs:
        if rk(b+[x])>len(b): b.append(x)
    assert len(b)==3
    T2c=conv(T0,n,list(K)+b); assert {t for t in T2c if not t&7}=={0b111000}, 'cubic is not b1 b2 b3'
    return b,T2c
def matinv3(M):
    A=[M[i]|(1<<(3+i)) for i in range(3)]
    for c in range(3):
        p=next(r for r in range(c,3) if A[r]>>c&1); A[c],A[p]=A[p],A[c]
        for r in range(3):
            if r!=c and A[r]>>c&1: A[r]^=A[c]
    return [a>>3 for a in A]
GL3=[M for M in itertools.product(range(1,8),repeat=3) if rk(list(M))==3]
def pmul(P,Q):
    R=collections.Counter()
    for (k1,f1) in P:
        for (k2,f2) in Q:
            if not (k1&k2) and not (f1&f2): R[(k1|k2,f1|f2)]^=1
    return [m for m,c in R.items() if c]
def line(T2c,M):
    Minv=matinv3(list(M)); R=collections.Counter()
    for t in T1c:
        R[(t&3,((t>>2)&7)|(((t>>5)&31)<<3))]^=1
    sub=[[(0,1<<k) for k in range(3) if Minv[m]>>k&1]+[(1<<(5+k),0) for k in range(3) if Minv[m]>>k&1] for m in range(3)]
    for t in T2c:
        P=[((t&7)<<2,((t>>6)&15)<<8)]
        for m in range(3):
            if t>>(3+m)&1: P=pmul(P,sub[m])
        for mm in P: R[mm]^=1
    C=[[] for _ in range(8)]; T2=[]
    for (K,fr),c in R.items():
        if not c: continue
        kc=bin(K).count('1'); assert kc>=1, 'K-degree-0 part does not cancel'
        if kc==1: C[K.bit_length()-1].append(fr)
        elif kc==2:
            ks=[k for k in range(8) if K>>k&1]; assert bin(fr).count('1')==1; T2+=[ks[0],ks[1],fr.bit_length()-1]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
def forms(K2,b,M):
    d=[]
    for k in range(3):
        f=0
        for m in range(3):
            if M[k]>>m&1: f^=b[m]
        d.append(A1[k]|(f<<10))
    return K1+[z<<10 for z in K2]+d
def so8(lines):
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
if __name__=='__main__':
    t0=time.time(); L3=rd('r283_ess3.txt')
    # dihedral reps of the 4285
    eidx={frozenset(e):k for k,e in enumerate(C5)}; tabs=[]
    for sg in (1,-1):
        for t in range(5):
            pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
            for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
            for i in range(5): p[5+i]=5+pv[i]
            tabs.append([sum(1<<p[w] for w in range(10) if x>>w&1) for x in range(1024)])
    seen=set(); reps=[]
    for K in L3:
        Sp=span(list(K)); key=min(tuple(sorted(tb[z] for z in Sp)) for tb in tabs)
        if key not in seen: seen.add(key); reps.append(K)
    print('three-dim subspaces with 3 essential variables:',len(L3),'| dihedral reps',len(reps),flush=True)
    data=[(K,)+essbasis(K) for K in reps]; print('essential bases computed, cubic = b1 b2 b3 verified for all | t=%.0f'%(time.time()-t0),flush=True)
    if MYARGV[1]=='validate':
        exec(open('r274.py').read().split("\nif __name__=='__main__'")[0].split("def so8")[0])
        T20=set(T0)|{t<<10 for t in T0}; random.seed(284); same=0
        for _ in range(3):
            K,b,T2c=random.choice(data); M=random.choice(GL3); g=forms(K,b,M)
            NB=complete(g,20); inv=invert(NB,20); img=[{1<<q for q in range(20) if inv[w]>>q&1} for w in range(20)]; T=set()
            for mono in T20:
                P={0}
                for w in range(20):
                    if mono>>w&1: P=pm(P,img[w])
                T^=P
            assert all(t&255 for t in T)
            Pg=P8([{t&~255 for t in T if t&255==1<<k} for k in range(8)],[t for t in T if bin(t&255).count('1')==2])
            A=so8([soline(Pg)])[0]; B=so8([line(T2c,M)])[0]; same+=(A[:5]==B[:5]); print('  generic',A[:5],'substitution',B[:5],flush=True)
        print('validation: identical on',same,'of 3 | t=%.0f'%(time.time()-t0))
    else:
        shard=int(MYARGV[2]); budget=float(MYARGV[3]); fn='r284_progress_%d.json'%shard
        st=json.load(open(fn)) if os.path.exists(fn) else {'next':0,'killers':0,'rank8':0,'pass':0,'flags':[],'passing':[],'kdim':{}}
        mine=list(range(shard,len(data),2))
        while st['next']<len(mine) and time.time()-t0<budget:
            q=mine[st['next']]; K,b,T2c=data[q]; out=so8([line(T2c,M) for M in GL3])
            for M,o in zip(GL3,out):
                st['killers']+=1; st['kdim'][str(o[0])]=st['kdim'].get(str(o[0]),0)+1
                if o[2]<0: st['flags'].append([q,list(M)]); continue
                st['rank8']+=o[3]
                if o[4]: st['pass']+=o[4]; st['passing'].append([q,list(M),o[4]])
            st['next']+=1; json.dump(st,open(fn,'w'))
        print('shard',shard,'K2 reps done',st['next'],'of',len(mine),'| killers',st['killers'],'| kernel dims',sorted(st['kdim'].items(),key=lambda z:int(z[0])),'| rank-8 classes',st['rank8'],'| passes',st['pass'],'in',len(st['passing']),'| flags',len(st['flags']),'| t=%.0f'%(time.time()-t0))
