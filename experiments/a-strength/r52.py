# Round 52: how often does the optimality certificate prod_i A_i B_i != 0 fire on random
# planted decompositions? (Then d(Q) = s by Theorem D and the decomposition is optimal.)
import random, itertools
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
rng=random.Random(9)
def rq(N,p): return {(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2) if rng.random()<p}
for N,s,p,T in [(8,2,0.5,200),(10,2,0.5,100),(12,2,0.5,40),(12,3,0.5,40),(14,3,0.3,15),(16,3,0.2,8),(16,4,0.15,6)]:
    fire=0
    for _ in range(T):
        P={0}
        for _ in range(2*s):
            P=pmul(P,rq(N,p))
            if not P: break
        fire+=bool(P)
    print('N',N,'s',s,'density',p,': certificate fires',fire,'/',T,flush=True)
