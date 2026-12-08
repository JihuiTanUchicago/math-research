# Round 1423: errors on the canonical tree of missed switches for near-exact detectors with triangle leaves.
# Detector = OR over k-sets V of an AND structure over triangles of V: 'chain' (left-deep over all C(k,3)
# triangles), 'balanced' (balanced binary over all), 'cover' (chain over a greedy triangle cover), 'drop3'
# (gate(W) = AND of gate(W - w_i), i = 0,1,2, down to triangles). Approximation: AND keeps unions <= L2
# (approximators of V-gates are empty when |V| > L2, so every switch is missed). Canonical tree: the first
# k-set V (lexicographic) that is a clique in Y. Errors D_g(Y) = 1 on V's AND structure classified
# X-side / small (minimal switching set within K of <= L2 vertices, greedy shrink) / large.
import random, itertools, sys
from math import comb
sys.path.insert(0,'experiments/s41')
from r1418_cert import plant, kcl, isclq
from r1419_exact import cover
def structure(V,mode):
    tris=list(itertools.combinations(V,3))
    if mode=='cover': tris=cover(V)
    if mode in ('chain','cover'):
        node=('leaf',tris[0])
        for T in tris[1:]: node=('and',[node,('leaf',T)])
        return node
    if mode=='balanced':
        nodes=[('leaf',T) for T in tris]
        while len(nodes)>1:
            nodes=[('and',nodes[i:i+2]) if i+1<len(nodes) else nodes[i] for i in range(0,len(nodes),2)]
        return nodes[0]
    if mode=='drop3':
        def g(W):
            if len(W)==3: return ('leaf',tuple(W))
            return ('and',[g([x for x in W if x!=W[i]]) for i in range(3)])
        return g(list(V))
def terms(node,L2,memo):
    key=id(node)
    if key in memo: return memo[key]
    if node[0]=='leaf': r={frozenset(node[1])}
    else:
        cur={frozenset()}
        for c in node[1]:
            cur={A|B for A in cur for B in terms(c,L2,memo) if len(A|B)<=L2}
        r=cur
    memo[key]=r; return r
def on(ts,G): return any(isclq(tuple(T),G) for T in ts)
def classify(root,L2,X,Y,K):
    memo={}; res=[]
    def walk(node):
        if node[0]=='leaf': return
        ch=node[1]
        D=lambda G: all(on(terms(c,L2,memo),G) for c in ch) and not on(terms(node,L2,memo),G)
        if D(Y):
            if D(X): res.append('X')
            else:
                A=list(K)
                for v in list(K):
                    B=[x for x in A if x!=v]
                    if len(B)>=2 and D(plant(X,B)): A=B
                res.append('small' if len(A)<=L2 else 'large')
        for c in ch: walk(c)
    walk(root); return res
def run(n,k,mode,L2,samples,seed=89):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    cnt=withlarge=0; tot={'X':0,'small':0,'large':0}; bigt=0
    tries=0
    while cnt<samples and tries<20*samples:
        tries+=1
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        if kcl(adj,n,k): continue
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        Vs=sorted(tuple(sorted(V)) for V in kcl(Y,n,k))
        V=Vs[0]; root=structure(V,mode)
        leaves=cover(V) if mode=='cover' else list(itertools.combinations(V,3))
        t=sum(1 for T in leaves if not isclq(T,adj))
        if t<=k/2: continue
        cnt+=1; res=classify(root,L2,adj,Y,K)
        for r in res: tot[r]+=1
        withlarge+= 'large' in res
    return cnt,withlarge,tot
print("mode n k L2 missed(t>k/2) with-large-error fraction | X small large")
for mode in ('chain','balanced','cover','drop3'):
    for n,k in [(16,5),(24,5),(20,6)]:
        for L2 in (3,4):
            c,w,t=run(n,k,mode,L2,60)
            print(f"{mode} {n} {k} {L2} {c} {w} {w/max(c,1):.2f} | {t['X']} {t['small']} {t['large']}")
            sys.stdout.flush()
