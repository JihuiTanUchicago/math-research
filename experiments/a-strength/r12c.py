from r12b import *
from r11 import evaluate_fast
import random, time
rng=random.Random(14)
def sparse_hide(N,steps):
    M=[1<<i for i in range(N)]
    for _ in range(steps):
        i,j=rng.sample(range(N),2); M[i]^=M[j]
    return M
def instance(N,k,dens):
    xm=(1<<k)-1; Q=set()
    xs2=list(itertools.combinations(range(k),2)); ys2=list(itertools.combinations(range(k,N),2))
    for a in xs2:
        for b in ys2:
            if rng.random()<dens: Q.add(sum(1<<i for i in a+b))
    for a in itertools.combinations(range(k),3):
        for y in range(k,N):
            if rng.random()<0.5: Q.add(sum(1<<i for i in a)|(1<<y))
    M=sparse_hide(N,N); H=transform(Q,M)
    Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<min(1,6.0/N)}
    perm=list(range(N)); rng.shuffle(perm)
    for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
    return Om,H,[M[i] for i in range(k)]
def same(U1,U2):
    return len(rank_basis(U1))==len(rank_basis(U2))==len(rank_basis(U1+U2))
ok=tot=0
for N,k,dens in [(30,3,0.5),(30,4,0.5),(40,4,0.4),(40,5,0.4),(50,4,0.3),(50,5,0.3),(60,5,0.25)]:
    Om,H,Upl=instance(N,k,dens)
    t0=time.time(); U,rank,att=recover(H,N,k,rng,tries=3000); t1=time.time()
    e=k*(N-1)-rank
    if U is None:
        print("N",N,"k",k,"|Q|",len(H),"deficiency",e,"NOT recovered in",att,"tries  %.1fs"%(t1-t0),flush=True); tot+=1; continue
    z1,_=evaluate_fast([Om,H],N,U); t2=time.time(); z2,_=evaluate_fast([Om,H],N,Upl)
    tot+=1; ok+=(z1==z2)
    print("N",N,"k",k,"|Q|",len(H),"deficiency",e,"tries",att,"same subspace as planted",same(U,Upl),"search %.1fs eval %.1fs"%(t1-t0,t2-t1),"Z",z1,z2,flush=True)
print("end-to-end consistent",ok,"/",tot)
