# Round 1417: gamma_A = P[all leaves of A switch | all off] / prod P[ell switches | ell off]
# for t = 2, 3 leaves (l-clique ORs over m-sets) whose supports share s vertices (a common core).
import random, itertools, sys
from math import comb
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def fval(U,l,adj): return any(isclq(T,adj) for T in itertools.combinations(U,l))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,t,s,samples,seed=53,target=0.4):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and s+t*(m+1-s)<=n: m+=1
    V=list(range(n)); rnd.shuffle(V)
    core=V[:s]; rest=V[s:]
    sets=[core+rest[i*(m-s):(i+1)*(m-s)] for i in range(t)]
    off=[0]*t; sw=[0]*t; alloff=0; allsw=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        X=[fval(U,l,adj) for U in sets]; Yv=[fval(U,l,Y) for U in sets]
        for i in range(t):
            if not X[i]: off[i]+=1; sw[i]+=Yv[i]
        if not any(X):
            alloff+=1; allsw+=all(Yv)
    r=[sw[i]/max(off[i],1) for i in range(t)]
    prod=1
    for x in r: prod*=x
    joint=allsw/max(alloff,1)
    return m,r,joint,joint/max(prod,1e-12),allsw
print("n k t shared m r_ell joint gamma_A (#joint events)  prediction (n/k)^... reference")
for n,k in [(24,5),(32,5),(32,6)]:
    for t,s in [(2,0),(2,1),(2,2),(3,0),(3,1)]:
        m,r,j,g,c=run(n,k,3,t,s,60000 if t==2 else 80000)
        print(f"{n} {k} {t} {s} {m} {[round(x,3) for x in r]} {j:.5f} {g:.2f} ({c})  n/k={n/k:.1f}")
        sys.stdout.flush()
