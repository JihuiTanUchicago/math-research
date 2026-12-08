# Round 1426: exact enumeration over X-edge patterns inside K (k = 5, 6) of the errors on the tree of K
# for chain, balanced, drop3 detectors with approximation parameter L2; P[some error on the tree is of
# Razborov size] (minimal switching set inside K of more than L2 vertices, found exhaustively).
import itertools, sys
sys.path.insert(0,'experiments/s41')
from r1423_nearexact import structure, terms, on
def errors(root,L2,X,Y,k):
    memo={}; out=[]
    def D(node,G):
        return all(on(terms(c,L2,memo),G) for c in node[1]) and not on(terms(node,L2,memo),G)
    def plant(G,B):
        H=G[:]
        for u in B:
            for v in B:
                if u!=v: H[u]|=1<<v
        return H
    def walk(node):
        if node[0]=='leaf': return
        if D(node,Y):
            if D(node,X): out.append('X')
            else:
                a=None
                for r in range(2,k+1):
                    for B in itertools.combinations(range(k),r):
                        if D(node,plant(X,B)): a=r; break
                    if a: break
                out.append('large' if a>L2 else 'small')
        for c in node[1]: walk(c)
    walk(root); return out
def enum(k,mode,L2,ps):
    E=list(itertools.combinations(range(k),2))
    root=structure(tuple(range(k)),mode)
    full=[0]*k
    for u,v in E: full[u]|=1<<v; full[v]|=1<<u
    res=[]  # (present count, has_large, n_errors)
    for mask in range(1<<len(E)):
        X=[0]*k; c=0
        for i,(u,v) in enumerate(E):
            if mask>>i&1: X[u]|=1<<v; X[v]|=1<<u; c+=1
        if c==len(E): continue
        er=errors(root,L2,X,full,k)
        res.append((c,'large' in er))
    out=[]
    for p in ps:
        tot=sum(p**c*(1-p)**(len(E)-c) for c,_ in res)
        lg=sum(p**c*(1-p)**(len(E)-c) for c,h in res if h)
        out.append(round(lg/tot,4))
    return out
ps=[0.43,0.34,0.24,0.14]
print("mode k L2 | P[some large error on tree | K not clique in X] at p =",ps)
for mode in ('chain','balanced','drop3'):
    for k,L2s in [(5,(3,4)),(6,(3,4,5))]:
        for L2 in L2s:
            print(mode,k,L2,enum(k,mode,L2,ps)); sys.stdout.flush()
