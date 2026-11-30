import r19
from r19 import *
from r20 import evaluate_batch
import random, itertools, time
rng=random.Random(22)
def planted_block(n,k):
    ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
    while True:
        Qb={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.6}
        if Qb: return Qb
for sizes in [[(8,3)]*4,[(10,4)]*3,[(8,3),(10,4),(8,2),(6,3)]]:
    N=sum(n for n,_ in sizes); Q=set(); off=0
    for n,k in sizes:
        Q|={m<<off for m in planted_block(n,k)}; off+=n
    M=[1<<i for i in range(N)]
    for _ in range(3*N):
        i,j=rng.sample(range(N),2); M[i]^=M[j]
    H=transform(Q,M)
    Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<8.0/N}
    perm=list(range(N)); rng.shuffle(perm)
    for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
    t0=time.time(); atoms,t=blocks(H,N)
    if atoms is None: print("N",N,"centroid too large:",t); continue
    U=[]; info=[]; fail=False
    for A in atoms:
        Qi=transform(H,A)
        if not Qi: continue
        Vi=rank_basis([r for r in A if r]); ni=len(Vi); B=complete(Vi,N); L=inverse_coords(B,N)
        Qloc=transform(Qi,L); ki,Ui,_=b2_alg(Qloc,ni,4)
        if ki is None: fail=True; break
        for u in Ui:
            g=0
            for j in range(ni):
                if u>>j&1: g^=B[j]
            U.append(g)
        info.append((ni,ki))
    t1=time.time()
    if fail or not in_filtration(H,U,N): print("N",N,"block search failed",info); continue
    z=evaluate_batch([Om,H],N,U); t2=time.time()
    Upl=[]; off=0
    for n,k in sizes:
        Upl+=[M[off+i] for i in range(k)]; off+=n
    zp=evaluate_batch([Om,H],N,Upl)
    print("N",N,"hidden blocks",sizes,"centroid dim",t,"found",info,"total cover",len(U),"decompose+search %.1fs evaluate %.1fs"%(t1-t0,t2-t1),"Z",z,"planted-cover Z",zp,flush=True)
