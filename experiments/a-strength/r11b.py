from r11 import *
import random, itertools, time
rng=random.Random(11)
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
def sparse_hide(N,steps):
    M=[1<<i for i in range(N)]
    for _ in range(steps):
        i,j=rng.sample(range(N),2); M[i]^=M[j]
    return M
def instance(N,k,nq,steps):
    xm=(1<<k)-1; Q=set()
    while len(Q)<nq:
        xs=rng.sample(range(k),min(k,rng.choice([2,2,3]))); ys=rng.sample(range(k,N),4-len(xs))
        Q.add(sum(1<<i for i in xs+ys))
    M=sparse_hide(N,steps); H=transform(Q,M)
    Om={(1<<i)|(1<<j) for i in range(N) for j in range(i) if rng.random()<min(1,6.0/N)}
    # ensure a perfect matching backbone so answers are not trivially 0
    perm=list(range(N)); rng.shuffle(perm)
    for a in range(0,N,2): Om.add((1<<perm[a])|(1<<perm[a+1]))
    return Om,H,[M[i] for i in range(k)]
ok=tot=0
for _ in range(25):
    N,k=rng.choice([(10,2),(12,3),(14,4)])
    Om,H,U=instance(N,k,12,N)
    z,_=evaluate_fast([Om,H],N,U); zb=brute_general(list(Om)+list(H),N)
    tot+=1; ok+=z==zb
print("fast evaluator vs brute:",ok,"/",tot,flush=True)
for N,k in [(30,4),(40,4),(50,5),(60,5),(60,6)]:
    Om,H,U=instance(N,k,60,N)
    t0=time.time(); z1,nd=evaluate_fast([Om,H],N,U); t1=time.time()
    extra=rng.randrange(1,1<<N)
    while len(rank_basis(U+[extra]))<k+1: extra=rng.randrange(1,1<<N)
    z2,_=evaluate_fast([Om,H],N,U+[extra]); t2=time.time()
    print("N",N,"k",k,"|Omega|",len(Om),"|Q|",len(H),"Z",z1,"Z via (k+1)-dim cover",z2,"dets",nd,"time %.1fs / %.1fs"%(t1-t0,t2-t1),flush=True)
