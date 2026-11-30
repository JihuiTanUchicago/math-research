# End-to-end: Z(Omega,Q) = top coeff of E(Omega)E(Q) over F2, via hidden double-cover subspace.
from dc import *
import random, itertools, time, sys
# GF(256)
EXP=[0]*512; LOG=[0]*256
x=1
for i in range(255):
    EXP[i]=x; LOG[x]=i
    x<<=1
    if x&256: x^=0x11d
for i in range(255,512): EXP[i]=EXP[i-255]
def gmul(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def ginv(a): return EXP[255-LOG[a]]
def gsqrt(a): return 0 if a==0 else EXP[(LOG[a]*128)%255]
def gdet(M):
    n=len(M); M=[r[:] for r in M]; d=1
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return 0
        M[c],M[p]=M[p],M[c]; d=gmul(d,M[c][c]); iv=ginv(M[c][c])
        for r in range(c+1,n):
            if M[r][c]:
                f=gmul(M[r][c],iv)
                for j in range(c,n):
                    if M[c][j]: M[r][j]^=gmul(f,M[c][j])
    return d
def peval(coefs,a):  # coefs: dict deg->count parity as int bitpoly
    r=0; pw=1; c=coefs
    while c:
        if c&1: r^=pw
        pw=gmul(pw,a); c>>=1
    return r
def interp(xs,ys):
    # Lagrange over GF(256) -> coefficient list
    n=len(xs); res=[0]*n
    for i in range(n):
        if ys[i]==0: continue
        num=[1]; den=1
        for j in range(n):
            if j==i: continue
            # num *= (t + xs[j])
            new=[0]*(len(num)+1)
            for d,cf in enumerate(num):
                new[d+1]^=cf; new[d]^=gmul(cf,xs[j])
            num=new; den=gmul(den,xs[i]^xs[j])
        s=gmul(ys[i],ginv(den))
        for d,cf in enumerate(num): res[d]^=gmul(cf,s)
    return res
def pmulmod(a,b,k):  # F2[t] bitpolys mod t^(k+1)
    r=0; mask=(1<<(k+1))-1
    while b:
        if b&1: r^=a
        a=(a<<1)&mask; b>>=1
    return r
def evaluate(Omega,Q,N,U):
    k=len(U); B=complete(U,N); L=inverse_coords(B,N)
    terms=list(transform(Omega,L))+list(transform(Q,L))
    xm=(1<<k)-1; m=N-k
    A=[]; c=[[] for _ in range(m)]; Bm={}
    for mono in terms:
        xs=mono&xm; ys=mono>>k; ny=pc(ys)
        assert ny<=2, "not a double cover"
        if ny==0: A.append(xs)
        elif ny==1: c[ys.bit_length()-1].append(xs)
        else:
            i=(ys&-ys).bit_length()-1; j=ys.bit_length()-1
            Bm.setdefault((i,j),[]).append(xs)
    D=3*m+1; pts=list(range(1,D+2)); assert D+2<256
    total=0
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
        for a in pts:
            M=[[0]*(2*m) for _ in range(2*m)]
            for (i,j),pl in Bp.items():
                v=peval(pl,a); M[i][j]=M[j][i]=v
            for i in range(m):
                v=peval(cp[i],a); M[i][m+i]=M[m+i][i]=v
                for j in range(m):
                    if i!=j: M[m+i][m+j]=1
            ys.append(gsqrt(gdet(M)))
        co=interp(pts,ys)
        assert all(v in (0,1) for v in co), co
        Pf=sum(v<<d for d,v in enumerate(co))&((1<<(k+1))-1)
        total^=pmulmod(Ap,Pf,k)
    return (total>>k)&1
def brute(Omega,Q,N):
    monos=list(Omega)+list(Q); by=[[] for _ in range(N)]
    for mo in monos: by[(mo&-mo).bit_length()-1].append(mo)
    full=(1<<N)-1; memo={full:1}
    def f(mask):
        if mask in memo: return memo[mask]
        v=(~mask&full); v=(v&-v).bit_length()-1; r=0
        for mo in by[v]:
            if mo&mask==0: r^=f(mask|mo)
        memo[mask]=r; return r
    return f(0)
def planted(N,k,dens,rng):
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    Q={mo for mo in monos if pc(mo&((1<<k)-1))>=2 and rng.random()<dens}
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: break
    return transform(Q,M), [M[i] for i in range(k)]
if __name__=="__main__":
    rng=random.Random(2718)
    tot=ok=nz=0; t_alg=t_br=0
    for N,k,reps in [(8,2,40),(10,2,40),(10,3,40),(12,3,30),(12,4,30),(14,3,20),(14,4,20),(16,4,10)]:
        for _ in range(reps):
            Q,_=planted(N,k,rng.choice([0.2,0.4]),rng)
            Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<rng.choice([0.3,0.6])}
            if not Q: continue
            t0=time.time(); S=Search(Q,N,k); U=S.run(); assert U is not None
            z=evaluate(Om,Q,N,U); t1=time.time(); zb=brute(Om,Q,N); t2=time.time()
            tot+=1; ok+=(z==zb); nz+=zb; t_alg+=t1-t0; t_br+=t2-t1
            if z!=zb: print("MISMATCH",N,k)
        print(N,k,"running agreement",ok,"/",tot,"nonzero",nz,flush=True)
    print("TOTAL",ok,"/",tot,"nonzero",nz,"alg %.1fs brute %.1fs"%(t_alg,t_br))
