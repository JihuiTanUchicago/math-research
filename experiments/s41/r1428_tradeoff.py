# Round 1428: r-restricted OR-chain. Per k-set V (sorted v_0 < ... < v_(k-1)): base triangle {v0,v1,v2};
# step j >= 3: OR over pairs (a,b) among the last r prefix vertices v_(j-r)..v_(j-1) of the triangle {a,b,v_j}.
# C = OR over V of the AND of all steps. (r = 2: one triangle per step, the plain chain.)
# (a) exact Razborov share on the tree of K (enumeration over X-patterns inside K, L2 = k - 1);
# (b) Monte Carlo: P[C(X) = 1], P[C(Y) = 1] (DFS over increasing sequences) at threshold density.
import itertools, random, sys
from math import comb
sys.path.insert(0,'experiments/s41')
from r1427_adversarial import terms, on, isclq
def build(k,r):
    node=('leaf',(0,1,2))
    for j in range(3,k):
        prev=list(range(max(0,j-r),j))
        node=('and',[node,('or',[('leaf',(a,b,j)) for a,b in itertools.combinations(prev,2)])])
    return node
def share(k,r,L2,ps):
    from r1427_adversarial import has_large
    E=list(itertools.combinations(range(k),2)); root=build(k,r)
    full=[0]*k
    for u,v in E: full[u]|=1<<v; full[v]|=1<<u
    res=[]
    for mask in range((1<<len(E))-1):
        X=[0]*k; c=0
        for i,(u,v) in enumerate(E):
            if mask>>i&1: X[u]|=1<<v; X[v]|=1<<u; c+=1
        res.append((c,has_large(root,L2,X,full,k)))
    return [round(sum(p**c*(1-p)**(len(E)-c) for c,h in res if h)/sum(p**c*(1-p)**(len(E)-c) for c,_ in res),3) for p in ps]
def fires(adj,n,k,r):
    def ext(seq):
        j=len(seq)
        if j==k: return True
        start=seq[-1]+1 if seq else 0
        for v in range(start,n-(k-j-1)):
            if j<3:
                if all(adj[u]>>v&1 for u in seq): 
                    if ext(seq+[v]): return True
            else:
                prev=seq[max(0,j-r):]
                ok=any((adj[a]>>b&1) and (adj[a]>>v&1) and (adj[b]>>v&1) for a,b in itertools.combinations(prev,2))
                if ok and ext(seq+[v]): return True
        return False
    return ext([])
def mc(n,k,r,samples,seed=101):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2)); fx=fy=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=adj[:]
        for u in K:
            for v in K:
                if u!=v: Y[u]|=1<<v
        fx+=fires(adj,n,k,r); fy+=fires(Y,n,k,r)
    return p,fx/samples,fy/samples
print("k r(candidate window) | exact Razborov share (L2 = k-1) at p = 0.43,0.34,0.24,0.14 | MC n: P[C(X)=1] P[C(Y)=1] adv")
for k in (5,6):
    for r in (2,3,4,k-1):
        if r>k-1: continue
        sh=share(k,r,k-1,[0.43,0.34,0.24,0.14])
        line=f"{k} {r} | {sh} |"
        for n in (24,32):
            p,fx,fy=mc(n,k,r,60)
            line+=f" n={n}: {fx:.2f} {fy:.2f} {fy-fx:+.2f};"
        print(line); sys.stdout.flush()
