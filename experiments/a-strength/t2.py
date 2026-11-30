from dc import *
import random,itertools,time
random.seed(31415)
N=7
cache={k:subspaces(N,k) for k in range(0,5)}
monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
ok=tot=0;dist={};mx=0
for t in range(60):
    if t%2==0:
        k=random.choice([2,3,4]); Q={m for m in monos if pc(m&((1<<k)-1))>=2 and random.random()<0.5}
        while True:
            M=[random.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        Q=transform(Q,M)
    else:
        Q={m for m in monos if random.random()<random.choice([0.15,0.4,0.7])}
    if not Q: continue
    kb=b2_brute(Q,N,cache)
    if kb is None: kb=5
    ka,P,nodes=b2_alg(Q,N,4)
    if ka is None: ka=5
    tot+=1; ok+=(ka==kb); dist[kb]=dist.get(kb,0)+1; mx=max(mx,nodes or 0)
    if ka!=kb: print("MISMATCH",kb,ka)
print("N=7 agreement",ok,"/",tot,dist,"max nodes",mx)
# scaling: hidden planted covers
for N,k in [(10,2),(10,3),(12,3),(12,4),(14,4)]:
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    found=0;nd=[];tm=[]
    for t in range(8):
        Q={m for m in monos if pc(m&((1<<k)-1))>=2 and random.random()<0.25}
        while True:
            M=[random.randrange(1,1<<N) for _ in range(N)]
            if len(rank_basis(M))==N: break
        Q=transform(Q,M)
        t0=time.time(); S=Search(Q,N,k); r=S.run(); tm.append(time.time()-t0)
        found+= r is not None and in_filtration(Q,r,N); nd.append(S.nodes)
    print(N,k,"found",found,"/8 nodes max",max(nd),"avg time %.2fs"%(sum(tm)/8))
