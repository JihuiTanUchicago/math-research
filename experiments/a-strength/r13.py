from r12b import *
import random, itertools, time, math
def recover2(Q,N,kmax,rng,budget=20000):
    pairs,kern,rank=flattening(Q,N)
    if not kern: return None,rank,0
    kmin=max(1,math.ceil(rank/(N-1)))
    tries=0
    while tries<budget:
        S=[]; goods=0; stale=0
        while tries<budget and stale<60:
            tries+=1
            v=0
            for kv in kern:
                if rng.random()<0.5: v^=kv
            rows=[r for r in rowspace(v,pairs,N) if r]
            own=rank_basis(rows)
            if N-len(own)<kmin: stale+=1; continue      # support too big: not inside Lambda^2(W)
            T=list(S)
            for r in own:
                for b in T: r=min(r,r^b)
                if r: T.append(r)
            if N-len(T)<kmin:
                if goods==0: S=own; goods=1
                else: stale+=1
                continue
            if len(T)>len(S) or goods==0:
                S=T; goods+=1
                if N-len(S)<=kmax:
                    U=annihilator(S,N)
                    if in_filtration(Q,U,N): return U,rank,tries
            else: stale+=1
    return None,rank,tries
if __name__=="__main__":
    rng=random.Random(15)
    stats={}
    for trial in range(70):
        N=rng.choice([14,16,18]); k=rng.choice([3,4,5])
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        dens=rng.choice([0.12,0.2,0.3,0.5])
        Q={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<dens}
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        H=transform(Q,M)
        r1=random.Random(trial); r2=random.Random(trial)
        U1,rank,a1=recover(H,N,k,r1,tries=6000)
        U2,_,a2=recover2(H,N,k,r2,budget=6000)
        e=k*(N-1)-rank; key=min(e,9)
        s=stats.setdefault(key,[0,0,0,0,0]); s[0]+=1; s[1]+=U1 is not None; s[2]+=a1; s[3]+=U2 is not None; s[4]+=a2
    print("deficiency e (9 = 9+): instances | triple-sampling recovered, tries | single-sampling recovered, tries")
    for key in sorted(stats):
        s=stats[key]; print(" e=%d: %d | %d, %d | %d, %d"%(key,s[0],s[1],s[2],s[3],s[4]))
