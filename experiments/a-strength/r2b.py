from dc import *
import random, itertools
rng=random.Random(7)
def hide(Q,N):
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: return transform(Q,M)
ok=tot=0;dist={}
for _ in range(40):
    n1,n2=rng.choice([(4,5),(5,5),(5,6),(4,6)])
    def rq(n):
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
        while True:
            q={m for m in ms if rng.random()<rng.choice([0.3,0.6])}
            if q: return q
    Q1,Q2=rq(n1),rq(n2)
    a,_,_=b2_alg(Q1,n1,n1); b,_,_=b2_alg(Q2,n2,n2)
    Q=set(Q1)|{m<<n1 for m in Q2}; N=n1+n2
    S=Search(hide(Q,N),N,a+b-1); below=S.run()   # must fail below a+b
    S2=Search(hide(Q,N),N,a+b); at=S2.run()
    tot+=1; good=(below is None and at is not None); ok+=good; dist[(a,b)]=dist.get((a,b),0)+1
    if not good: print("NONADDITIVE",a,b)
print("additivity",ok,"/",tot,dist)
