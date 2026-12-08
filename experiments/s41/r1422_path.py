# Round 1422: errors on the canonical certificate tree of missed output switches.
# Layered circuits (leaves: 3-clique ORs over m-sets; AND fan-in 2 / OR fan-in 3), approximation with
# parameter L2: AND keeps unions of size <= L2, OR takes the union of terms (no plucking).
# Missed switch: C(X) = 0, C(Y) = 1, C~(Y) = 0. Canonical tree at Y: OR -> first child true at Y, AND -> all.
# Erring AND gates on the tree (D_g(Y) = 1) classified: X (D_g(X) = 1), small (minimal switching set <= L2
# vertices, greedy shrink inside K), large (> L2).
import random, itertools, sys
from math import comb
def isclq(T,adj):
    T=list(T); return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,L2,P,NL,W,T,samples,seed=83,target=0.5):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and m+1<=n//2: m+=1
    leaves=[rnd.sample(range(n),m) for _ in range(NL)]
    gates=[]  # (type, children) ; ids: leaves 0..NL-1, then gates
    prev=list(range(NL)); nid=NL
    for _ in range(P):
        cur=[]
        for _ in range(W): gates.append(('AND',rnd.sample(prev,2))); cur.append(nid); nid+=1
        prev=cur; cur=[]
        for _ in range(W): gates.append(('OR',rnd.sample(prev,T))); cur.append(nid); nid+=1
        prev=cur
    out=prev
    terms={i:{frozenset(c) for c in itertools.combinations(leaves[i],l)} for i in range(NL)}
    for gi,(typ,ch) in enumerate(gates):
        g=NL+gi
        if typ=='OR': terms[g]=set().union(*[terms[c] for c in ch])
        else:
            a,b=ch; s=set()
            for A in terms[a]:
                for B in terms[b]:
                    U=A|B
                    if len(U)<=L2: s.add(U)
            terms[g]=s
    def exact(G):
        v=[any(isclq(T,G) for T in itertools.combinations(U,l)) for U in leaves]
        for typ,ch in gates: v.append(all(v[c] for c in ch) if typ=='AND' else any(v[c] for c in ch))
        return v
    def apx_on(g,G): return any(isclq(T,G) for T in terms[g])
    def D(g,G):
        typ,ch=gates[g-NL]; return all(apx_on(c,G) for c in ch) and not apx_on(g,G)
    stats={'missed':0,'nolarge':0,'X':0,'small':0,'large':0,'sw':0}
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        vX=exact(adj)
        if any(vX[o] for o in out): continue
        K=rnd.sample(range(n),k); Y=plant(adj,K); vY=exact(Y)
        if not any(vY[o] for o in out): continue
        stats['sw']+=1
        if any(apx_on(o,Y) for o in out): continue
        stats['missed']+=1
        root=next(o for o in out if vY[o])
        stack=[root]; seen=set(); found_large=False
        while stack:
            g=stack.pop()
            if g in seen or g<NL: continue
            seen.add(g); typ,ch=gates[g-NL]
            if typ=='OR': stack.append(next(c for c in ch if vY[c]))
            else:
                stack.extend(ch)
                if D(g,Y):
                    if D(g,adj): stats['X']+=1; continue
                    A=list(K)
                    for v in list(K):
                        B=[x for x in A if x!=v]
                        if len(B)>=2 and D(g,plant(adj,B)): A=B
                    if len(A)<=L2: stats['small']+=1
                    else: stats['large']+=1; found_large=True
        stats['nolarge']+= not found_large
    return stats
print("n k L2 P switches missed missed-without-large-path-error | path error counts X small large")
for n,k in [(24,5),(32,5),(32,6)]:
    for L2 in (4,5):
        for P in (1,2):
            s=run(n,k,3,L2,P,30,16,3,250)
            print(f"{n} {k} {L2} {P} {s['sw']} {s['missed']} {s['nolarge']} | {s['X']} {s['small']} {s['large']}")
            sys.stdout.flush()
