# Round 60: the W = 0 case for s(a T_{C5}) = 2, exact formulation.
# If T = X_1 + X_2 with X_i a Lemma L piece living on a subspace V_i (dim <= 6), then
# Xi_i = ann(V_i) (dim >= 4) satisfy Xi_1 cap Xi_2 = 0 and T(xi, eta, .) = 0 for all
# xi in Xi_1, eta in Xi_2.  Search: is there a 4-dim Xi_1 whose T-orthogonal K has
# dim K - dim(K cap Xi_1) >= 4 ?   (Necessary condition; exhaustive DFS with pruning.)
import sys, time
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
T=[(i,j,5+k) for k,(i,j) in enumerate(edges)]
# M[k] = alternating matrix of dT/dv_k  (rows as bitmasks)
M=[[0]*N for _ in range(N)]
for t in T:
    for k in t:
        p,q=[v for v in t if v!=k]
        M[k][p]^=1<<q; M[k][q]^=1<<p
def Mxi(xi):
    rows=[0]*N
    for k in range(N):
        if (xi>>k)&1:
            for p in range(N): rows[p]^=M[k][p]
    return rows
def nullspace(rows):
    piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    out=[]
    for f in range(N):
        if f in piv: continue
        v=1<<f
        for h in piv:
            if (piv[h]>>f)&1: v|=1<<h
        out.append(v)
    return out
def rank(vs):
    piv={}; r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def reduce_basis(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    return tuple(sorted(piv.values()))
rowsof={xi:Mxi(xi) for xi in range(1,1<<N)}
seen=set(); found=[]; nodes=0; t0=time.time()
def ok(basis):
    rows=[]
    for xi in basis: rows+=rowsof[xi]
    K=nullspace(rows)
    return len(K)-(len(K)+len(basis)-rank(list(K)+list(basis)))>=4, K
def dfs(basis):
    global nodes
    nodes+=1
    if len(basis)==4:
        found.append(basis); return True
    span=set()
    for c in range(1<<len(basis)):
        v=0
        for i,b in enumerate(basis):
            if (c>>i)&1: v^=b
        span.add(v)
    for v in range(1,1<<N):
        if v in span: continue
        nb=reduce_basis(list(basis)+[v])
        if nb in seen: continue
        seen.add(nb)
        good,K=ok(nb)
        if good:
            if dfs(nb): return True
        if time.time()-t0>250: return False
    return False
res=dfs(())
print('nodes',nodes,'subspaces visited',len(seen),'time %.0fs'%(time.time()-t0),'timed out' if time.time()-t0>250 else 'complete')
print('FOUND Xi_1 =',found[0] if found else None)
if found:
    g,K=ok(found[0]); print('  K dim',len(K))
