import sys,json,time,os,itertools,collections,random
MYARGV=list(sys.argv)
exec(open('r265.py').read().split("\nif __name__=='__main__'")[0])
FV=[1<<i for i in range(7,20)]; Q0=[a|b for a,b in itertools.combinations(FV,2)]
def setup(k3,k4):
    g=list(k3)+[x<<10 for x in k4]
    NB=complete(g,20); inv=invert(NB,20); img=[{1<<j for j in range(20) if inv[w]>>j&1} for w in range(20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    C=[{t&~127 for t in T if t&127==1<<k} for k in range(7)]
    T2=[t for t in T if bin(t&127).count('1')==2]
    assert all(bin(t&127).count('1') in (1,2,3) for t in T)
    return C,T2
class Pair:
    def __init__(s,k3,k4):
        s.C,s.T2=setup(k3,k4); s.m4={}; s.ucache={}
        s.CC={(k,l):s.e4(pm(s.C[k],s.C[l])) for k in range(7) for l in range(k+1,7)}
    def e4(s,S): return sum(1<<s.m4.setdefault(t,len(s.m4)) for t in S)
    def Cu(s,u):
        r=set()
        for k in range(7):
            if u>>k&1: r^=s.C[k]
        return r
    def udata(s,u):
        if u in s.ucache: return s.ucache[u]
        cu=s.Cu(u); basis={}; null=[]
        for i,q in enumerate(Q0):
            v=s.e4(pm(cu,{q})); comb=1<<i
            while v:
                h=v.bit_length()-1; b=basis.get(h)
                if b is None: basis[h]=(v,comb); break
                v^=b[0]; comb^=b[1]
            else: null.append({Q0[k] for k in range(len(Q0)) if comb>>k&1})
        s.ucache[u]=(cu,basis,null); return s.ucache[u]
    def test(s,u,B):
        cu,basis,null=s.udata(u)
        v=0
        for k in range(7):
            for l in range(k+1,7):
                if B[k]>>l&1: v^=s.CC[(k,l)]
        comb=0
        while v:
            h=v.bit_length()-1; b=basis.get(h)
            if b is None: return 'S0 unsolvable'
            v^=b[0]; comb^=b[1]
        R0={Q0[k] for k in range(len(Q0)) if comb>>k&1}
        D=[]
        for k in range(7):
            d=set()
            for a in range(7):
                if B[a]>>k&1: d^=s.C[a]
            if u>>k&1: d^=R0
            D.append(d)
        m3={}
        def enc(j,S): return sum(1<<m3.setdefault((j,t),len(m3)) for t in S)
        mD=[[pm(D[k],{m}) for m in FV] for k in range(7)]
        cols=[]
        for k in range(7):
            for mi in range(13):
                cols.append(enc(k,mD[k][mi]))                              # diagonal s_kk
                for l in range(k+1,7): cols.append(enc(l,mD[k][mi])^enc(k,mD[l][mi]))
        gens=[cu]+null
        for G in gens:
            for m in FV:
                p=pm(G,{m})
                for j in range(7): cols.append(enc(j,p))
        tau=0
        for t in s.T2:
            ks=[k for k in range(7) if t>>k&1]; m=t&~127
            tau^=enc(ks[1],pm(D[ks[0]],{m}))
        return 'pass' if elim(cols,tau) else 'FAIL'
def liftB(cb,M):
    B=[0]*7
    for a in range(6):
        for b in range(a+1,6):
            if M[a]>>b&1:
                x,y_=cb[a],cb[b]
                for k in range(7):
                    if x>>k&1:
                        for l in range(7):
                            if y_>>l&1 and k!=l: B[k]^=1<<l; B[l]^=1<<k
    return B
if __name__=='__main__':
    ri=int(MYARGV[1]); lo=int(MYARGV[2]); hi=int(MYARGV[3]); mode=MYARGV[4]
    st=json.load(open('r265_rep%d.json'%ri)); k3=reps[ri]; P=Pair(k3,K2); t0=time.time()
    if mode=='validate':
        random.seed(7); idxs=random.sample(range(len(st['orbits'])),40); agree=0; ta=tb=0
        for i in idxs:
            u,cb,M=st['orbits'][i]; t1=time.time(); a=P.test(u,liftB(cb,M)); t2=time.time()
            n_,sl,T=instance(k3,K2,u,cb,M); b=joint(set(T))[0]; t3=time.time(); ta+=t2-t1; tb+=t3-t2
            agree+=(a==b)
        print('validation vs r265.joint: agree',agree,'of',len(idxs),'| fast %.3f s per case, old %.3f s per case'%(ta/len(idxs),tb/len(idxs)))
    else:
        res=collections.Counter(); bad=[]
        for i in range(lo,min(hi,len(st['orbits']))):
            u,cb,M=st['orbits'][i]; r=P.test(u,liftB(cb,M)); res[r]+=1
            if r!='FAIL': bad.append(i)
        json.dump({'lo':lo,'hi':hi,'res':dict(res),'bad':bad},open('r266_rep%d_%d_%d.json'%(ri,lo,hi),'w'))
        print('rep',ri,'range',lo,hi,dict(res),'not excluded:',bad[:10],'| %.0f s'%(time.time()-t0))
