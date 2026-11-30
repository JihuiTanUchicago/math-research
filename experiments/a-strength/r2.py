from dc import *
from lb import flat_rank
import random, itertools, math
rng=random.Random(7)
def hide(Q,N):
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: return transform(Q,M)
# direct sums of t disjoint monomials: flattening bound vs exact b2
for t in (1,2,3):
    N=4*t; Q={0b1111<<(4*i) for i in range(t)}
    k,P,nodes=b2_alg(hide(Q,N),N,2*t)
    print("t",t,"N",N,"exact b2",k,"flattening bound",math.ceil(flat_rank(Q,N)/(N-1)))
# additivity test: b2(Q1 + Q2 on disjoint variables) == b2(Q1)+b2(Q2), random small pieces
ok=tot=0
for _ in range(40):
    n1,n2=rng.choice([(5,5),(5,6),(6,6),(4,6)])
    def rq(n):
        ms=[sum(1<<i for i in c) for c in itertools.combinations(range(n),4)]
        while True:
            q={m for m in ms if rng.random()<rng.choice([0.2,0.5])}
            if q: return q
    Q1,Q2=rq(n1),rq(n2)
    a,_,_=b2_alg(Q1,n1,n1); b,_,_=b2_alg(Q2,n2,n2)
    Q={m for m in Q1}|{m<<n1 for m in Q2}; N=n1+n2
    c,_,_=b2_alg(hide(Q,N),N,a+b)
    tot+=1; ok+=(c==a+b)
    if c!=a+b: print("NONADDITIVE",a,b,c)
print("additivity",ok,"/",tot)
