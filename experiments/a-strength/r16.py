from r12b import rowspace, annihilator
from dc import *
import itertools, random, time
def flat26(P,N):
    pairs=[(a,b) for a in range(N) for b in range(a)]
    pidx={(1<<a)|(1<<b):i for i,(a,b) in enumerate(pairs)}
    qidx={}
    rows=[0]*len(pairs)
    for m in P:
        bits=[i for i in range(N) if m>>i&1]
        for a,b in itertools.combinations(bits,2):
            p=(1<<a)|(1<<b); q=m^p
            if q not in qidx: qidx[q]=len(qidx)
            rows[pidx[p]]|=1<<qidx[q]
    piv={}; kern=[]
    for i in range(len(pairs)):
        v=rows[i]; t=1<<i
        while v:
            h=v.bit_length()-1
            if h in piv:
                pv,pt=piv[h]; v^=pv; t^=pt
            else: piv[h]=(v,t); break
        if v==0: kern.append(t)
    return pairs,kern,len(pairs)-len(kern)
def recover6(P,N,kmax,rng,tries=300):
    pairs,kern,rank=flat26(P,N)
    for attempt in range(tries):
        if attempt==0: sample=kern
        else:
            v=0
            for kv in kern:
                if rng.random()<0.5: v^=kv
            sample=[v]
            v=0
            for kv in kern:
                if rng.random()<0.5: v^=kv
            sample.append(v)
        S=[]
        for v in sample:
            for r in rowspace(v,pairs,N):
                for b in S: r=min(r,r^b)
                if r: S.append(r)
            if len(S)==N: break
        if not (1<=N-len(S)<=kmax): continue
        U=annihilator(S,N)
        if in_filtration(P,U,N,4): return U,rank,len(kern),attempt+1
    return None,rank,len(kern),tries
rng=random.Random(17)
stats={}
t0=time.time()
for trial in range(40):
    if time.time()-t0>420: break
    N=rng.choice([10,12]); k=rng.choice([4,5]); dens=rng.choice([0.3,0.6])
    m6=[sum(1<<i for i in c) for c in itertools.combinations(range(N),6)]
    P={m for m in m6 if pc(m&((1<<k)-1))>=4 and rng.random()<dens}
    if not P: continue
    M=[1<<i for i in range(N)]
    for _ in range(2*N):
        i,j=rng.sample(range(N),2); M[i]^=M[j]
    H=transform(P,M)
    U,rank,kd,att=recover6(H,N,k,rng)
    good=U is not None
    same=good and len(rank_basis(U+[M[i] for i in range(k)]))==k and len(U)==k
    predicted_free=(N-k)*(N-k-1)//2 - (k*(k-1)*(k-2)*(k-3)//24)
    key=(N,k); s=stats.setdefault(key,[0,0,0,0]); s[0]+=1; s[1]+=good; s[2]+=same; s[3]+=(kd==predicted_free)
for key in sorted(stats): print("N,k",key,"instances, recovered, equals planted, kernel dim equals C(N-k,2)-C(k,4):",stats[key])
print("time %.0fs"%(time.time()-t0))
