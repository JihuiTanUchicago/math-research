import z3, itertools, time, sys
def qs_ge(N,cells,q,p,timeout=200):
    s=z3.Solver(); s.set('timeout',timeout*1000); W=8
    A=[[z3.BitVec(f'a{i}_{v}',W) for v in range(N)] for i in range(q)]
    for i in range(q):
        for v in range(N): s.add(z3.ULT(A[i][v],p))
    for idx in itertools.product(range(q),repeat=4):
        acc=z3.BitVecVal(0,W)
        for c in cells:
            t=z3.BitVecVal(1,W)
            for f in range(4): t=z3.URem(t*A[idx[f]][c[f]],p)
            acc=z3.URem(acc+t,p)
        s.add(acc==(1 if len(set(idx))==1 else 0))
    return s.check()
def build(H,n):
    N=3*n+len(H); base=[(a,n+b,2*n+c,3*n+j) for j,(a,b,c) in enumerate(H)]
    return N,sorted({tuple(c[p] for p in perm) for c in base for perm in itertools.permutations(range(4))})
p=int(sys.argv[1])
for H,nu in [([(0,0,0),(0,1,1)],1),([(0,0,0),(1,1,1)],2),([(0,0,1),(0,1,0),(1,0,0)],1)]:
    N,cells=build(H,2)
    for q in [nu,nu+1]:
        t=time.time(); print(f"F{p} H={H} nu={nu}: Qs>={q}? {qs_ge(N,cells,q,p)} [{time.time()-t:.0f}s]",flush=True)
