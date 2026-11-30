from dc import *
import itertools, random, time
def flattening(Q,N):
    pairs=[(a,b) for a in range(N) for b in range(a)]
    idx={(1<<a)|(1<<b):i for i,(a,b) in enumerate(pairs)}
    D=len(pairs); rows=[0]*D
    for m in Q:
        bits=[i for i in range(N) if m>>i&1]
        for a,b in itertools.combinations(bits,2):
            p=(1<<a)|(1<<b); rows[idx[p]]|=1<<idx[m^p]
    piv={}; kern=[]
    for i in range(D):
        v=rows[i]; t=1<<i
        while v:
            h=v.bit_length()-1
            if h in piv:
                pv,pt=piv[h]; v^=pv; t^=pt
            else:
                piv[h]=(v,t); break
        if v==0: kern.append(t)
    return pairs,kern,D-len(kern)
def rowspace(t,pairs,N):
    rowsN=[0]*N; i=0
    while t:
        if t&1:
            a,b=pairs[i]; rowsN[a]|=1<<b; rowsN[b]|=1<<a
        t>>=1; i+=1
    return rowsN
def annihilator(S,N):
    pivcols={}
    for s in S:
        for h,r in pivcols.items():
            if s>>h&1: s^=r
        if s:
            h=s.bit_length()-1
            for hh in list(pivcols):
                if pivcols[hh]>>h&1: pivcols[hh]^=s
            pivcols[h]=s
    U=[]
    for f in range(N):
        if f in pivcols: continue
        v=1<<f
        for h,r in pivcols.items():
            if r>>f&1: v|=1<<h
        U.append(v)
    return U
def recover(Q,N,kmax,rng,tries=4000,t=3):
    pairs,kern,rank=flattening(Q,N)
    if not kern: return None,rank,0
    for attempt in range(tries):
        if attempt==0: sample=kern      # e = 0 case: whole kernel
        else:
            sample=[]
            for _ in range(t):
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
        if N-len(S)<1 or N-len(S)>kmax: continue
        U=annihilator(S,N)
        if in_filtration(Q,U,N): return U,rank,attempt+1
    return None,rank,tries
if __name__=="__main__":
    rng=random.Random(13)
    stats={}
    for trial in range(90):
        N=rng.choice([12,14,16]); k=rng.choice([2,3,4,5])
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
        dens=rng.choice([0.3,0.6])
        Q={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<dens}
        while True:
            M=[rng.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        H=transform(Q,M)
        U,rank,att=recover(H,N,k,rng)
        e=k*(N-1)-rank
        key=(k,min(e,6)); a,b,c=stats.get(key,(0,0,0)); stats[key]=(a+1,b+(U is not None),c+att)
    print("(k, deficiency e [6 = 6 or more]) -> instances, recovered, total tries")
    for key in sorted(stats): print(" ",key,stats[key])
