"""Round 1491: (i) 4-drop edges are exactly edges uv with u, v outside supp(ker A_U) and omega_U(u, v) = 0,
where omega_U(u, v) = e_u . y_v with A_U y_v = e_v (random test); (ii) disjoint union of k paths P4 has b(U) = k, I(U) = 4k."""
import random, itertools
def rank(rows):
    rows=list(rows); r=0
    for bit in range(64):
        p=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
def sub_rank(adj,S):
    S=list(S); return rank([sum(1<<b for b,y in enumerate(S) if adj[x]>>y&1) for x in S])
def solve(adj,S,target):
    # find y on S with A_S y = e_target, brute force over small S
    S=list(S)
    for mask in range(1<<len(S)):
        ok=all((sum((adj[x]>>S[b]&1) for b in range(len(S)) if mask>>b&1)&1)==(x==target) for x in S)
        if ok: return {S[b] for b in range(len(S)) if mask>>b&1}
    return None
def kernel_support(adj,S):
    S=list(S); sup=set()
    for mask in range(1,1<<len(S)):
        if all((sum((adj[x]>>S[b]&1) for b in range(len(S)) if mask>>b&1)&1)==0 for x in S):
            sup|={S[b] for b in range(len(S)) if mask>>b&1}
    return sup
random.seed(1491); bad=0; tested=0
for trial in range(3000):
    n=random.randint(4,8); adj=[0]*n
    for u,v in itertools.combinations(range(n),2):
        if random.random()<0.45: adj[u]|=1<<v; adj[v]|=1<<u
    U=range(n); r=sub_rank(adj,U); sup=kernel_support(adj,U)
    for u,v in itertools.combinations(U,2):
        if not adj[u]>>v&1: continue
        drop4 = sub_rank(adj,[x for x in U if x not in (u,v)])==r-4
        if u in sup or v in sup: pred=False
        else:
            y=solve(adj,U,v); pred=(u not in y)
        tested+=1; bad+= (drop4!=pred)
print("characterization test: edges", tested, "mismatches", bad)
for k in (1,2,3,4):
    n=4*k; adj=[0]*n
    for t in range(k):
        for a,b in ((0,1),(1,2),(2,3)):
            adj[4*t+a]|=1<<(4*t+b); adj[4*t+b]|=1<<(4*t+a)
    U=list(range(n)); r=sub_rank(adj,U); j=r//2-1
    b=sum(1 for u,v in itertools.combinations(U,2) if adj[u]>>v&1 and sub_rank(adj,[x for x in U if x not in (u,v)])==2*j-2)
    I=0
    for x,y in itertools.combinations(U,2):
        Z=[t for t in U if t not in (x,y)]
        if sub_rank(adj,Z)!=2*j: continue
        for w in (x,y):
            if sub_rank(adj,Z+[w])!=2*j: continue
            I+=sum(1 for z in Z if adj[z]>>w&1)
    print("k=%d copies of P4: r(U)=%d, b(U)=%d, I(U)=%d"%(k,r,b,I))
