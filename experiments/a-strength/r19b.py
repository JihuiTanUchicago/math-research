from r19 import *
from grassmann import brute
import random, itertools, time
rng=random.Random(20)
def planted_block(n,k):
    ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
    while True:
        Qb={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<0.6}
        if Qb: return Qb
# diagnose small blocks
for sizes in [[(6,2)]*3]:
    N=sum(n for n,_ in sizes); Q=set(); off=0
    for n,k in sizes:
        Q|={m<<off for m in planted_block(n,k)}; off+=n
    print("diagnosis: 3 blocks of (6,2): centroid dimension",len(centroid(Q,N)),"(unhidden)")
ok=tot=0
for sizes in [[(8,3)]*2,[(8,3)]*4,[(8,3)]*5,[(10,4)]*3,[(8,3),(10,4),(8,2)],[(8,3)]*6]:
    for rep in range(2):
        N=sum(n for n,_ in sizes); Q=set(); off=0
        for n,k in sizes:
            Q|={m<<off for m in planted_block(n,k)}; off+=n
        M=[1<<i for i in range(N)]
        for _ in range(3*N):
            i,j=rng.sample(range(N),2); M[i]^=M[j]
        H=transform(Q,M)
        Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<min(0.4,8.0/N)}
        perm=list(range(N)); rng.shuffle(perm)
        for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
        t0=time.time(); r=solve_blocks(Om,H,N,4); dt=time.time()-t0
        tot+=1
        if r is None: print("N",N,"blocks",len(sizes),"FAILED centroid dim",len(centroid(H,N)),"%.1fs"%dt,flush=True); continue
        z,U,info,t=r
        zp,_=evaluate_fast([Om,H],N,[M[i] for off2 in [0] for i in []] or U)  # placeholder
        # independent check: planted cover (union of block covers, mapped through M)
        Upl=[]; off=0
        for n,k in sizes:
            Upl+= [M[off+i] for i in range(k)]; off+=n
        zp,_=evaluate_fast([Om,H],N,Upl)
        ok+=(z==zp)
        print("N",N,"hidden blocks",len(sizes),"centroid dim",t,"blocks found",info,"total cover",len(U),"Z",z,"planted-cover Z",zp,"%.1fs"%dt,flush=True)
print("consistent",ok,"/",tot)
