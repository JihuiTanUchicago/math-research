# Round 1476: slot-side characterization. For T (no u, v) with B = A_T, a = A_(T,u), b = A_(T,v):
# u surplus at T (rank(A_(T+u)) = rank(A_(T+u+v))) iff
#   [a not in col(B) and (b in col(B) or a+b in col(B))]  or  [a, b in col(B) and omega(a,b) = x0.b = 1 where B x0 = a].
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import pivots
import numpy as np
def solve(B,c):
    # solve B x = c over GF(2); return x or None
    n=B.shape[0]; M=np.concatenate([B%2,c.reshape(-1,1)%2],axis=1).astype(np.int64); r=0; piv=[]
    for col in range(n):
        p=[i for i in range(r,n) if M[i,col]]
        if not p: continue
        M[[r,p[0]]]=M[[p[0],r]]
        for i in range(n):
            if i!=r and M[i,col]: M[i]^=M[r]
        piv.append(col); r+=1
    if any(M[i,n] for i in range(r,n)): return None
    x=np.zeros(n,np.int64)
    for i,col in enumerate(piv): x[col]=M[i,n]
    return x
def mat(a,S): return np.array([[(a[x]>>y)&1 for y in S] for x in S],dtype=np.int64).reshape(len(S),len(S))
def col(a,S,z): return np.array([(a[x]>>z)&1 for x in S],dtype=np.int64)
def predicted_u(a,T,u,v):
    S=sorted(T)
    if not S: return False
    B=mat(a,S); av=col(a,S,u); bv=col(a,S,v)
    xa=solve(B,av); xb=solve(B,bv); xab=solve(B,(av+bv)%2)
    if xa is None: return xb is not None or xab is not None
    return xb is not None and int(xa@bv)%2==1
tot=0; mism=0
def run(graphs):
    global tot,mism
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        for (u,v) in pivots(a):
            rest=[i for i in range(len(a)) if i not in (u,v)]
            for r in range(len(rest)+1):
                for T in itertools.combinations(rest,r):
                    actual=sub_rank(a,list(T)+[u])==sub_rank(a,list(T)+[u,v])
                    tot+=1; mism+= actual!=predicted_u(a,T,u,v)
N=6; pairs=list(itertools.combinations(range(N),2))
run(adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs),7))
random.seed(1476); p7=list(itertools.combinations(range(7),2))
run(adj_from(7,[e for e in p7 if random.random()<0.5]) for _ in range(300))
print(f"u-surplus characterization: {tot} (graph, pivot, T) cases, mismatches {mism}")
