from dc import *
from r11 import EXP, LOG, interp_low, pmulmod, evaluate_fast, gm
import numpy as np, time, random, itertools
EXP8=EXP.astype(np.int16); LOG8=LOG.astype(np.int16)
def vmul(a,b):
    return np.where((a==0)|(b==0),0,EXP8[LOG8[a]+LOG8[b]])
def gdet_batch(M):
    # M: (P,n,n) int16 over GF(256); returns dets (P,)
    P,n,_=M.shape; M=M.copy(); det=np.ones(P,dtype=np.int16); ar=np.arange(P)
    for c in range(n):
        col=M[:,c:,c]!=0
        has=col.any(axis=1); piv=c+col.argmax(axis=1)
        det=np.where(has,det,0)
        # swap rows c and piv
        rc=M[ar,c,:].copy(); rp=M[ar,piv,:].copy()
        M[ar,c,:]=rp; M[ar,piv,:]=rc
        pv=M[:,c,c]
        det=vmul(det,np.where(pv==0,1,pv))*(has)
        inv=np.where(pv==0,0,EXP8[255-LOG8[np.where(pv==0,1,pv)]])
        if c+1<n:
            f=vmul(M[:,c+1:,c],inv[:,None])
            M[:,c+1:,c:]^=vmul(f[:,:,None],M[:,c,c:][:,None,:])
    return det
def evaluate_batch(terms_in,N,U):
    k=len(U); B=complete(U,N); L=inverse_coords(B,N)
    terms=[]
    for T in terms_in: terms+=list(transform(T,L))
    xm=(1<<k)-1; m=N-k
    A=[]; c=[[] for _ in range(m)]; Bm={}; maxc=0; maxb=0
    for mono in terms:
        xs=mono&xm; ys=mono>>k; ny=pc(ys); assert ny<=2
        if ny==0: A.append(xs)
        elif ny==1: c[ys.bit_length()-1].append(xs); maxc=max(maxc,pc(xs))
        else:
            i=(ys&-ys).bit_length()-1; j=ys.bit_length()-1
            Bm.setdefault((i,j),[]).append(xs); maxb=max(maxb,pc(xs))
    D=min(max(maxc,maxb)*m, max(maxc*m,(maxb*m)//2+maxc))+1
    pts=list(range(1,D+2)); assert D+2<256,D
    P=len(pts)
    pw=np.zeros((k+2,P),dtype=np.int16)
    for pi,a in enumerate(pts):
        v=1
        for d in range(k+2):
            pw[d,pi]=v; v=gm(v,a)
    base=np.zeros((P,2*m,2*m),dtype=np.int16)
    base[:,m:,m:]=(1-np.eye(m,dtype=np.int16))[None]
    entries=[((i,j),lst) for (i,j),lst in Bm.items()]+[((i,m+i),c[i]) for i in range(m) if c[i]]
    isq=(128*np.arange(255))%255
    total=0
    for p in range(1<<k):
        Ap=1
        for J in A:
            if J&~p==0: Ap=pmulmod(Ap,1|(1<<pc(J)),k)
        if Ap==0: continue
        M=base.copy()
        for (i,j),lst in entries:
            deg=0
            for J in lst:
                if J&~p==0: deg^=1<<pc(J)
            if deg:
                v=np.zeros(P,dtype=np.int16); d=0
                while deg:
                    if deg&1: v^=pw[d]
                    deg>>=1; d+=1
                M[:,i,j]=v; M[:,j,i]=v
        det=gdet_batch(M)
        ys=[0 if x==0 else int(EXP[(int(LOG[x])*128)%255]) for x in det.tolist()]
        co=interp_low(pts,ys,k)
        assert all(v in (0,1) for v in co)
        Pf=sum(v<<d for d,v in enumerate(co))&((1<<(k+1))-1)
        total^=pmulmod(Ap,Pf,k)
    return (total>>k)&1
if __name__=="__main__":
    rng=random.Random(21)
    def inst(N,k,nq):
        Q=set()
        while len(Q)<nq:
            xs=rng.sample(range(k),min(k,rng.choice([2,2,3]))); ys=rng.sample(range(k,N),4-len(xs))
            Q.add(sum(1<<i for i in xs+ys))
        M=[1<<i for i in range(N)]
        for _ in range(N):
            i,j=rng.sample(range(N),2); M[i]^=M[j]
        H=transform(Q,M)
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<min(1,6.0/N)}
        perm=list(range(N)); rng.shuffle(perm)
        for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
        return Om,H,[M[i] for i in range(k)]
    ok=tot=0
    for _ in range(12):
        N,k=rng.choice([(12,3),(16,4),(20,5)])
        Om,H,U=inst(N,k,20)
        z1,_=evaluate_fast([Om,H],N,U); z2=evaluate_batch([Om,H],N,U); tot+=1; ok+=z1==z2
    print("batch evaluator == previous evaluator:",ok,"/",tot,flush=True)
    for N,k in [(24,8),(28,10),(32,12)]:
        Om,H,U=inst(N,k,150)
        t0=time.time(); z=evaluate_batch([Om,H],N,U); t1=time.time()
        line="N %d k %d |Q| %d batch %.1fs Z %d"%(N,k,len(H),t1-t0,z)
        if k<=8:
            z0,_=evaluate_fast([Om,H],N,U); line+="  previous evaluator %.1fs Z %d"%(time.time()-t1,z0)
        print(line,flush=True)
