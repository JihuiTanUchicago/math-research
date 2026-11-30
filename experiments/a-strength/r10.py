# Theorem 10 test: mixed-degree systems (2,4,6): every monomial of degree d has >= d-2 factors in a hidden k-dim U.
from pipe import *
import pipe, itertools, random, time
rng=random.Random(10)
def evaluate_general(terms_in,N,U):
    k=len(U); B=complete(U,N); L=inverse_coords(B,N)
    terms=[]
    for T in terms_in: terms+=list(transform(T,L))
    xm=(1<<k)-1; m=N-k
    A=[]; c=[[] for _ in range(m)]; Bm={}
    for mono in terms:
        xs=mono&xm; ys=mono>>k; ny=pc(ys)
        assert ny<=2
        if ny==0: A.append(xs)
        elif ny==1: c[ys.bit_length()-1].append(xs)
        else:
            i=(ys&-ys).bit_length()-1; j=ys.bit_length()-1
            Bm.setdefault((i,j),[]).append(xs)
    D=k*m+1; pts=list(range(1,D+2)); assert D+2<256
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
        co=interp(pts,ys); assert all(v in (0,1) for v in co)
        Pf=sum(v<<d for d,v in enumerate(co))&((1<<(k+1))-1)
        total^=pmulmod(Ap,Pf,k)
    return (total>>k)&1
def brute_general(monos,N):
    by=[[] for _ in range(N)]
    for mo in monos: by[(mo&-mo).bit_length()-1].append(mo)
    full=(1<<N)-1; memo={full:1}
    def f(mask):
        if mask in memo: return memo[mask]
        v=(~mask&full); v=(v&-v).bit_length()-1; r=0
        for mo in by[v]:
            if mo&mask==0: r^=f(mask|mo)
        memo[mask]=r; return r
    return f(0)
ok=tot=nz=found=0; t0=time.time()
for N,k,reps in [(10,4,20),(12,4,14),(12,5,8)]:
    for _ in range(reps):
        xm=(1<<k)-1
        m4=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        m6=[sum(1<<i for i in c) for c in itertools.combinations(range(N),6)]
        Q4={m for m in m4 if pc(m&xm)>=2 and rng.random()<0.25}
        Q6={m for m in m6 if pc(m&xm)>=4 and rng.random()<0.5}
        if k==3: Q6=set()  # degree 6 needs >=4 factors in U
        Q3=set()
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        H4=transform(Q4,M); H6=transform(Q6,M)
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<0.5}
        tasks=[(frozenset(H4),4,2)]
        if H6: tasks.append((frozenset(H6),6,4))
        S=Search(H4,N,k); U=S.dfs([],frozenset(tasks))
        if U is None: print("search failed"); continue
        assert in_filtration(H4,U,N,2) and (not H6 or in_filtration(H6,U,N,4))
        found+=1
        z=evaluate_general([Om,H4,H6],N,U); zb=brute_general(list(Om)+list(H4)+list(H6),N)
        tot+=1; ok+=z==zb; nz+=zb
    print(N,k,"agreement",ok,"/",tot,"nonzero",nz,"with sextic part:",bool(Q6),"%.0fs"%(time.time()-t0),flush=True)
