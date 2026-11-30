import random, itertools, time
from dc import *
import grassmann
from r31 import wedge
from r20 import evaluate_batch
from r30 import eval_strength
from r34 import eval_mixed_strength
rng=random.Random(42)
def hidden_cover(N,k):
    Q=set()
    for a in itertools.combinations(range(k),2):
        for b in itertools.combinations(range(k,N),2):
            if rng.random()<0.5: Q.add(sum(1<<i for i in a+b))
    for a in itertools.combinations(range(k),3):
        for y in range(k,N):
            if rng.random()<0.5: Q.add(sum(1<<i for i in a)|(1<<y))
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: break
    return transform(Q,M),[M[i] for i in range(k)]
def prods(N,s):
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
    return As,Bs
ok=tot=0; t00=time.time()
cases=[('cover',18,3,0),('cover',20,4,0),('cover',22,3,0),('cover',20,5,0),
       ('strength',18,0,1),('strength',20,0,2),('strength',22,0,2),('strength',18,0,1),
       ('mixed',18,3,1),('mixed',20,3,1),('mixed',22,4,1),('mixed',24,3,2)]
for kind,N,k,s in cases:
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    Om={m for m in mon2 if rng.random()<0.5}
    if kind=='cover':
        Q,U=hidden_cover(N,k); ref=evaluate_batch([Om,Q],N,U)
    elif kind=='strength':
        As,Bs=prods(N,s); Q=set()
        for A,B in zip(As,Bs): Q^=wedge(A,B)
        ref=eval_strength(Om,As,Bs,N)
    else:
        Qc,U=hidden_cover(N,k); As,Bs=prods(N,s); Q=set(Qc)
        for A,B in zip(As,Bs): Q^=wedge(A,B)
        ref=eval_mixed_strength(Om,Qc,As,Bs,N,U)
    t0=time.time(); r=grassmann.solve_any(Om,Q,N); dt=time.time()-t0; tot+=1
    if r is None: print(kind,"N",N,"k",k,"s",s,"-> NOT SOLVED %.1fs"%dt,flush=True); continue
    ok+=(r[0]==ref)
    print(kind,"N",N,"k",k,"s",s,"-> found:",r[1],"| Z",r[0],"ref",ref,"OK" if r[0]==ref else "MISMATCH","%.1fs"%dt,flush=True)
print("solved correctly",ok,"/",tot,"total %.0fs"%(time.time()-t00))
