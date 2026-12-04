# Local search over F_2 for a restriction of <n,n,n> to <q>: X_i = sum of s rank-one terms a b^T, Z_j likewise.
# N_ij = X_i^T Z_j in M_n(F_2) (16-bit ints for n = 4). Need: diag N_ii independent modulo K = span{N_ij, i != j}.
# Score = rank(K + diag) - rank(K) (= q when successful).
import random, sys, time
n=int(sys.argv[1]); q=int(sys.argv[2]); s=int(sys.argv[3]); T=float(sys.argv[4]); seed=int(sys.argv[5])
random.seed(seed)
def rank(vs):
    basis=[]  # gaussian elimination on ints
    for v in vs:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v)
    return len(basis), basis
def mat_from_terms(terms):  # terms list of (a,b) n-bit ints -> matrix rows as list of n-bit ints: M = sum a b^T
    rows=[0]*n
    for a,b in terms:
        for r in range(n):
            if a>>r&1: rows[r]^=b
    return rows
def prod(Xt,Z):  # X^T Z where X, Z given as rows (X rows indexed by G): (X^T Z)[r][c] = sum_G X[G][r] Z[G][c]
    out=0
    for r in range(n):
        row=0
        for G in range(n):
            if Xt[G]>>r&1: row^=Z[G]
        out|=row<<(n*r)
    return out
def score(state):
    Xs=[mat_from_terms(t) for t in state[0]]; Zs=[mat_from_terms(t) for t in state[1]]
    off=[prod(Xs[i],Zs[j]) for i in range(q) for j in range(q) if i!=j]
    rk,basis=rank(off)
    diag=[prod(Xs[i],Zs[i]) for i in range(q)]
    rk2,_=rank(basis+diag)
    return rk2-rk, rk
rnd=lambda: random.randrange(1,1<<n)
best_overall=0; t0=time.time()
while time.time()-t0<T:
    state=[[[(rnd(),rnd()) for _ in range(s)] for _ in range(q)] for _ in range(2)]
    sc,_=score(state); stall=0
    while stall<400 and time.time()-t0<T:
        side=random.randrange(2); i=random.randrange(q); k=random.randrange(s); w=random.randrange(2)
        old=state[side][i][k]
        new=list(old); new[w]=rnd(); state[side][i][k]=tuple(new)
        sc2,_=score(state)
        if sc2>=sc:
            if sc2>sc: stall=0
            else: stall+=1
            sc=sc2
        else: state[side][i][k]=old; stall+=1
        if sc==q: break
    if sc>best_overall:
        best_overall=sc; print(f"t={time.time()-t0:.0f}s best score {sc} of {q}",flush=True)
    if sc==q:
        print("FOUND",state,flush=True); break
print("final best",best_overall)
