import random, itertools, sys, time
sys.setrecursionlimit(10000)
def pc(x): return bin(x).count("1")
def mul_lin(poly, form):
    out=set()
    f=[i for i in range(form.bit_length()) if form>>i&1]
    for m in poly:
        for i in f:
            if not m>>i&1: out ^= {m|1<<i}
    return out
def transform(T, L):
    # substitute e_j -> L[j] (bitmask in new coords)
    out=set()
    for m in T:
        poly={0}
        j=0; mm=m
        while mm:
            if mm&1: poly=mul_lin(poly,L[j])
            mm>>=1; j+=1
            if not poly: break
        out ^= poly
    return out
def rank_basis(vecs):
    basis=[]  # reduced, list of (vec)
    for v in vecs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return basis
def complete(P,N):
    B=list(P); red=rank_basis(P)
    for i in range(N):
        v=1<<i; w=v
        for b in red: w=min(w,w^b)
        if w: red.append(w); B.append(v)
    return B
def inverse_coords(B,N):
    # B: basis vectors (old coords). return L[j]=coords of e_j in basis B
    rows=[(B[i],1<<i) for i in range(N)]
    L=[0]*N
    for col in range(N):
        piv=next(r for r in range(col,N) if rows[r][0]>>col&1)
        rows[col],rows[piv]=rows[piv],rows[col]
        for r in range(N):
            if r!=col and rows[r][0]>>col&1:
                rows[r]=(rows[r][0]^rows[col][0],rows[r][1]^rows[col][1])
    for col in range(N): L[col]=rows[col][1]
    return L
def support(T,n):
    vs={}
    for m in T:
        for i in range(n):
            if m>>i&1:
                mu=m^(1<<i); vs[mu]=vs.get(mu,0)^(1<<i)
    return rank_basis([v for v in vs.values() if v])
def contract(T,delta):
    out=set()
    for m in T:
        x=m&delta
        while x:
            b=x&-x; out^={m^b}; x^=b
    return out
def in_filtration(Q,P,N,b=2):
    B=complete(P,N); L=inverse_coords(B,N); T=transform(Q,L); pm=(1<<len(P))-1
    return all(pc(m&pm)>=b for m in T)
class Search:
    def __init__(s,Q,N,k): s.Q=frozenset(Q); s.N=N; s.k=k; s.nodes=0; s.seen=set()
    def run(s): return s.dfs([],frozenset([(s.Q,4,2)]))
    def dfs(s,P,tasks):
        key=(tuple(sorted(rank_basis(P))) ,tasks)
        # canonical-ish key: use reduced echelon
        if key in s.seen: return None
        s.seen.add(key); s.nodes+=1
        N=s.N;p=len(P);n=N-p
        B=complete(P,N); L=inverse_coords(B,N); pm=(1<<p)-1
        res=[]
        for (T,d,b) in tasks:
            Tn=transform(T,L); groups={}
            for m in Tn:
                J=m&pm
                if pc(J)<b: groups.setdefault(J,set()).add(m>>p)
            for J,R in groups.items(): res.append((frozenset(R),d-pc(J),b-pc(J)))
        if not res:
            return P if in_filtration(s.Q,P,N) else None
        if p>=s.k: return None
        res.sort(key=lambda t:(t[1]-t[2],len(t[0])))
        T,d,b=res[0]
        S=support(T,n)
        toold=lambda c: __import__('functools').reduce(lambda a,i:a^B[p+i],[i for i in range(n) if c>>i&1],0)
        # Branch A
        if p+len(S)<=s.k:
            r=s.dfs(P+[toold(c) for c in S],tasks)
            if r is not None: return r
        if d-b>=1:
            F=complete(S,n); Finv=inverse_coords(F,n)  # Finv[j]=coords of e_j in basis F
            sdim=min(s.k-p+1,len(S))
            duals=[sum(((Finv[j]>>i)&1)<<j for j in range(n)) for i in range(sdim)]
            for c in range(1,1<<sdim):
                delta=0
                for i in range(sdim):
                    if c>>i&1: delta^=duals[i]
                T2=contract(T,delta)
                if not T2: continue
                Lb=[B[p+i] for i in range(n)]
                T2old=frozenset(transform(T2,Lb))
                r=s.dfs(P,tasks|{(T2old,d-1,b)})
                if r is not None: return r
        return None
def b2_alg(Q,N,kmax):
    for k in range(kmax+1):
        S=Search(Q,N,k); r=S.run()
        if r is not None: return k,r,S.nodes
    return None,None,None
def subspaces(N,k):
    # all reduced echelon bases of dim k
    seen=set()
    def rec(basis,start):
        if len(basis)==k:
            yield list(basis); return
    # enumerate via canonical RREF: brute by spans
    out=set()
    def span(bs):
        s={0}
        for b in bs: s|={x^b for x in s}
        return frozenset(s)
    frontier={frozenset([0])}
    for _ in range(k):
        nf=set()
        for sp in frontier:
            for v in range(1,1<<N):
                if v not in sp: nf.add(frozenset(sp|{x^v for x in sp}))
        frontier=nf
    return [rank_basis(sorted(sp-{0},reverse=True)) for sp in frontier]
def b2_brute(Q,N,cache):
    for k in range(N+1):
        for P in cache[k]:
            if in_filtration(Q,P,N): return k
if __name__=="__main__":
    random.seed(2718)
    N=6
    cache={k:subspaces(N,k) for k in range(0,5)}
    print("subspace counts",{k:len(v) for k,v in cache.items()})
    monos=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    ok=0;tot=0;dist={};maxnodes=0
    for t in range(150):
        dens=random.choice([0.1,0.2,0.3,0.5,0.7])
        Q={m for m in monos if random.random()<dens}
        if t%3==0:
            # planted: random k-dim cover then random basis change
            k=random.choice([2,3]); Q=set()
            for m in monos:
                if pc(m&((1<<k)-1))>=2 and random.random()<0.6: Q.add(m)
            while True:
                M=[random.randrange(1,1<<N) for _ in range(N)]
                if len(rank_basis(M))==N: break
            Q=transform(Q,M)
        if not Q: continue
        kb=b2_brute(Q,N,cache); ka,P,nodes=b2_alg(Q,N,4)
        tot+=1; ok+=(ka==kb and in_filtration(Q,P,N)); dist[kb]=dist.get(kb,0)+1; maxnodes=max(maxnodes,nodes)
        if ka!=kb: print("MISMATCH",kb,ka,sorted(Q))
    print("N=6 exact agreement",ok,"/",tot,"b2 distribution",dist,"max nodes",maxnodes)
