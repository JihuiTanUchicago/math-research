# Round 1408: depth-2 circuit C = OR_j AND(f_j1, f_j2), f = OR of l-cliques over all l-subsets of a random
# m-set U (U_j1, U_j2 sharing at most one vertex, so their edge sets are disjoint). K uniform k-set.
# Split adv(C) into: small part (an AND_j switches 0 -> 1 with one input already on in X) and
# large part (both inputs off in X, both switch); compare the small part with 2 rho* ln(1/beta),
# rho* = max relative switch probability of an input (estimated), beta = P[C(X) = 0].
import random, itertools, sys
from math import comb, log
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def fval(U,l,adj): return any(isclq(T,adj) for T in itertools.combinations(U,l))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,S,samples,seed=17):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<0.3 and m+1<=n//2: m+=1
    gates=[]
    for _ in range(S):
        U1=rnd.sample(range(n),m); rest=[v for v in range(n) if v not in U1]
        U2=rnd.sample(rest,m-1)+[rnd.choice(U1)]
        gates.append((U1,U2))
    offX=0; onY=0; small=0; large=0; f_on=0; f_sw=0; nf=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        vals=[(fval(U1,l,adj),fval(U2,l,adj),fval(U1,l,Y),fval(U2,l,Y)) for U1,U2 in gates]
        cX=any(a and b for a,b,_,_ in vals); cY=any(c and d for _,_,c,d in vals)
        offX+= not cX
        if cY and not cX:
            onY+=1
            sm=any((a or b) and c and d for a,b,c,d in vals)
            small+=sm; large+= (not sm)
        for a,b,c,d in vals[:20]:
            nf+=2; f_on+=a+b; f_sw+=(c and not a)+(d and not b)
    beta=offX/samples; adv=onY/samples
    q=f_on/nf; rho=(f_sw/nf)/max(q,1e-9)
    return p,m,beta,adv,small/samples,large/samples,q,rho
for n,k,l,S,sm in [(16,5,3,10,3000),(24,5,3,20,2000),(32,5,3,30,1500),(16,6,3,10,3000),(24,6,3,20,2000),(32,6,3,30,1500)]:
    p,m,beta,adv,s,lg,q,rho=run(n,k,l,S,sm)
    print(f"n={n} k={k} l={l} S={S} p={p:.3f} m={m} q={q:.3f} beta={beta:.3f} adv={adv:.4f} small={s:.4f} large={lg:.4f} rho*={rho:.3f} bound 2rho*ln(1/beta)={2*rho*log(1/max(beta,1e-9)):.4f}")
    sys.stdout.flush()
