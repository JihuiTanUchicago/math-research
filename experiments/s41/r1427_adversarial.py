# Round 1427: adversarial (non-exact) tree: gate_j = AND(gate_(j-1), OR over pairs a < b < j of triangle {a,b,j})
# for j = 2..k-1 (gate_1... base = triangle {0,1,2}); approximation keeps AND unions <= L2, OR = union of terms.
# Exact enumeration over X-patterns inside K of P[some AND error on the tree of K is of Razborov size],
# compared with the chain detector (single triangle per step).
import itertools, sys
def isclq(T,adj):
    T=list(T); return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def build(k,mode):
    node=('leaf',(0,1,2))
    for j in range(3,k):
        if mode=='chain':
            nxt=[('leaf',(j-2,j-1,j))] if False else [('leaf',T) for T in itertools.combinations(range(j+1),3) if j in T][:1]
            node=('and',[node,nxt[0]])
        else:
            node=('and',[node,('or',[('leaf',(a,b,j)) for a,b in itertools.combinations(range(j),2)])])
    return node
def terms(node,L2,memo):
    key=id(node)
    if key in memo: return memo[key]
    if node[0]=='leaf': r={frozenset(node[1])}
    elif node[0]=='or': r=set().union(*[terms(c,L2,memo) for c in node[1]])
    else:
        cur={frozenset()}
        for c in node[1]: cur={A|B for A in cur for B in terms(c,L2,memo) if len(A|B)<=L2}
        r=cur
    memo[key]=r; return r
def on(ts,G): return any(isclq(T,G) for T in ts)
def has_large(root,L2,X,Y,k):
    memo={}
    def plant(G,B):
        H=G[:]
        for u in B:
            for v in B:
                if u!=v: H[u]|=1<<v
        return H
    found=False
    def walk(node):
        nonlocal found
        if node[0]=='leaf': return
        if node[0]=='or':
            walk(node[1][0]); return
        D=lambda G: all(on(terms(c,L2,memo),G) for c in node[1]) and not on(terms(node,L2,memo),G)
        if D(Y) and not D(X):
            a=None
            for r in range(2,k+1):
                for B in itertools.combinations(range(k),r):
                    if D(plant(X,B)): a=r; break
                if a: break
            if a>L2: found=True
        for c in node[1]: walk(c)
    walk(root); return found
def enum(k,mode,L2,ps):
    E=list(itertools.combinations(range(k),2)); root=build(k,mode)
    full=[0]*k
    for u,v in E: full[u]|=1<<v; full[v]|=1<<u
    res=[]
    for mask in range((1<<len(E))-1):
        X=[0]*k; c=0
        for i,(u,v) in enumerate(E):
            if mask>>i&1: X[u]|=1<<v; X[v]|=1<<u; c+=1
        res.append((c,has_large(root,L2,X,full,k)))
    return [round(sum(p**c*(1-p)**(len(E)-c) for c,h in res if h)/sum(p**c*(1-p)**(len(E)-c) for c,_ in res),4) for p in ps]
ps=[0.43,0.34,0.24,0.14]
print("mode k L2 | P[some large error on tree] at p =",ps)
for k,L2s in [(5,(3,4)),(6,(3,4,5))]:
    for L2 in L2s:
        for mode in ('chain','orchain'):
            print(mode,k,L2,enum(k,mode,L2,ps)); sys.stdout.flush()
