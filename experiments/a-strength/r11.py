from dc import *
import numpy as np, random, itertools, time
EXP=np.zeros(512,dtype=np.int32); LOG=np.zeros(256,dtype=np.int32)
x=1
for i in range(255):
    EXP[i]=x; LOG[x]=i; x<<=1
    if x&256: x^=0x11d
EXP[255:510]=EXP[0:255]
def vmul(a,b):
    r=EXP[LOG[a]+LOG[b]]; return np.where((a==0)|(b==0),0,r)
def gdet(M):
    M=M.copy(); n=M.shape[0]; d=1
    for c in range(n):
        nz=np.nonzero(M[c:,c])[0]
        if len(nz)==0: return 0
        p=c+nz[0]
        if p!=c: M[[c,p]]=M[[p,c]]
        piv=int(M[c,c]); d=int(EXP[LOG[d]+LOG[piv]]); inv=int(EXP[255-LOG[piv]])
        if c+1<n:
            f=vmul(M[c+1:,c],np.int32(inv))
            M[c+1:,c:]^=vmul(f[:,None],M[c,c:][None,:])
    return d
def gsqrt(a): return 0 if a==0 else int(EXP[(int(LOG[a])*128)%255])
def gm(a,b): return 0 if a==0 or b==0 else int(EXP[LOG[a]+LOG[b]])
def interp_low(xs,ys,deg):
    # coefficients 0..deg of interpolating polynomial via Newton-free Lagrange (python ints), n ~ 100
    n=len(xs); res=[0]*n
    # master polynomial prod (t+x_j)
    master=[1]
    for xj in xs:
        new=[0]*(len(master)+1)
        for d,cf in enumerate(master):
            new[d+1]^=cf; new[d]^=gm(cf,xj)
        master=new
    for i in range(n):
        if ys[i]==0: continue
        # divide master by (t+x_i)
        q=[0]*n; rem=0
        for d in range(n,0,-1):
            q[d-1]=master[d]^rem; rem=gm(q[d-1],xs[i])
        den=1
        for j in range(n):
            if j!=i: den=gm(den,xs[i]^xs[j])
        s=gm(ys[i],int(EXP[255-LOG[den]]))
        for d in range(n): res[d]^=gm(q[d],s)
    return res
def pmulmod(a,b,k):
    r=0; mask=(1<<(k+1))-1
    while b:
        if b&1: r^=a
        a=(a<<1)&mask; b>>=1
    return r
def evaluate_fast(terms_in,N,U):
    k=len(U); B=complete(U,N); L=inverse_coords(B,N)
    terms=[]
    for T in terms_in: terms+=list(transform(T,L))
    xm=(1<<k)-1; m=N-k
    A=[]; c=[[] for _ in range(m)]; Bm={}
    maxc=0;maxb=0
    for mono in terms:
        xs=mono&xm; ys=mono>>k; ny=pc(ys); assert ny<=2
        if ny==0: A.append(xs)
        elif ny==1: c[ys.bit_length()-1].append(xs); maxc=max(maxc,pc(xs))
        else:
            i=(ys&-ys).bit_length()-1; j=ys.bit_length()-1
            Bm.setdefault((i,j),[]).append(xs); maxb=max(maxb,pc(xs))
    D=max(maxc*m,(maxb*m)//2+maxc)+1; D=min(D,max(maxc,maxb)*m+1)
    pts=list(range(1,D+2)); assert D+2<256,(D)
    total=0; ndet=0
    for p in range(1<<k):
        Ap=1
        for J in A:
            if J&~p==0: Ap=pmulmod(Ap,1|(1<<pc(J)),k)
        if Ap==0: continue
        def poly(lst):
            r=0
            for J in lst:
                if J&~p==0: r^=1<<pc(J)
            return r
        cp=[poly(l) for l in c]; Bp={ij:poly(l) for ij,l in Bm.items()}
        ys=[]
        powt={}
        for a in pts:
            pw=[1]
            for _ in range(k+1): pw.append(gm(pw[-1],a))
            def pe(pl):
                r=0;d=0
                while pl:
                    if pl&1: r^=pw[d]
                    pl>>=1;d+=1
                return r
            M=np.zeros((2*m,2*m),dtype=np.int32)
            M[m:,m:]=1-np.eye(m,dtype=np.int32)
            for (i,j),pl in Bp.items():
                v=pe(pl); M[i,j]=M[j,i]=v
            for i in range(m):
                v=pe(cp[i]); M[i,m+i]=M[m+i,i]=v
            ys.append(gsqrt(gdet(M))); ndet+=1
        co=interp_low(pts,ys,k)
        assert all(v in (0,1) for v in co)
        Pf=sum(v<<d for d,v in enumerate(co))&((1<<(k+1))-1)
        total^=pmulmod(Ap,Pf,k)
    return (total>>k)&1, ndet
