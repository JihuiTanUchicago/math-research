from r13 import recover2
from r12b import *
from r11 import evaluate_fast
import random, itertools, time
rng=random.Random(18)
def hide_matrix(N,w):
    while True:
        M=[(1<<i) for i in range(N)]
        for i in range(N):
            for j in rng.sample(range(N),w): M[i]|=1<<j
        if len(rank_basis(M))==N: return M
def max_T(H,N):
    forb=set()
    for m in H:
        bits=[i for i in range(N) if m>>i&1]
        for t in itertools.combinations(bits,3): forb.add(t)
    best=[0]
    def dfs(T,start):
        if len(T)>best[0]: best[0]=len(T)
        if len(T)+(N-start)<=best[0]: return
        for v in range(start,N):
            if all((a,b,v) not in forb for a,b in itertools.combinations(T,2)):
                dfs(T+[v],v+1)
    dfs([],0)
    return best[0]
for N,k,w in [(20,3,3),(24,4,3),(30,4,3),(36,4,3),(40,5,3)]:
    xs2=list(itertools.combinations(range(k),2)); ys2=list(itertools.combinations(range(k,N),2))
    Q=set()
    for a in xs2:
        for b in ys2:
            if rng.random()<0.5: Q.add(sum(1<<i for i in a+b))
    M=hide_matrix(N,w); t0=time.time(); H=transform(Q,M); th=time.time()-t0
    Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<6.0/N}
    perm=list(range(N)); rng.shuffle(perm)
    for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
    t0=time.time(); mt=max_T(H,N); t1=time.time()
    U,rank,att=recover2(H,N,k,rng,budget=4000); t2=time.time()
    if U is None: print("N",N,"k",k,"recovery failed, deficiency",k*(N-1)-rank); continue
    z,_=evaluate_fast([Om,H],N,U); t3=time.time()
    zp,_=evaluate_fast([Om,H],N,[M[i] for i in range(k)])
    print("N",N,"|Q|",len(H),"min coordinate double cover",N-mt,"linear cover found",len(U),"deficiency",k*(N-1)-rank,
          "recover %.1fs eval %.1fs"%(t2-t1,t3-t2),"Z",z,"(planted cover gives",zp,")",flush=True)
