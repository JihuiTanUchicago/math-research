# Round 1471: planted response function G(x) = E_K[(-1)^(Delta_K P(x))] - 1, Delta_K P(x) = P(x OR E(K)) - P(x).
# Identity adv(P) = |E_X[(-1)^P G]|/2; compare adv with P[flip] = -E[G]/2, ||G||_2/2 and Act for the triangle parity on K_6 (exact), K_7 (sampled).
import numpy as np, itertools, math
rng=np.random.default_rng(1471); p=math.exp(-2)
def run(n,k,samples=None):
    E=list(itertools.combinations(range(n),2)); N=len(E); idx={e:i for i,e in enumerate(E)}
    tri=[(idx[(a,b)],idx[(a,c)],idx[(b,c)]) for a,b,c in itertools.combinations(range(n),3)]
    if samples is None:
        X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int8); w=X.sum(1); mu=p**w*(1-p)**(N-w)
    else:
        X=(rng.random((samples,N))<p).astype(np.int8); mu=np.full(samples,1.0/samples)
    def val(Z): return (sum(Z[:,a]&Z[:,b]&Z[:,c] for a,b,c in tri)%2).astype(np.int8)
    P0=val(X); G=np.zeros(len(X)); Ks=list(itertools.combinations(range(n),k)); act=0.0
    for K in Ks:
        m=np.zeros(N,np.int8)
        for e in itertools.combinations(K,2): m[idx[e]]=1
        G+=(1-2*(val(X|m)^P0))/len(Ks)
        EK={idx[e] for e in itertools.combinations(K,2)}
        act+=sum(p**len([e for e in t if e not in EK])-p**3 for t in tri)/len(Ks)
    G-=1
    adv=abs(np.dot(mu,(1-2*P0)*G))/2; flip=-np.dot(mu,G)/2; l2=math.sqrt(np.dot(mu,G*G))/2
    print(f"K_{n}, k={k}{' (sampled '+str(samples)+')' if samples else ' (exact)'}: adv={adv:.4f}  P[flip]={flip:.4f}  ||G||_2/2={l2:.4f}  Act={act:.3f}  adv/P[flip]={adv/flip:.3f}")
for k in (3,4): run(6,k)
for k in (3,4,5): run(7,k,samples=300000)
