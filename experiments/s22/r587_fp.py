# Over F_p: is Q(<4> - S) >= 3 for singleton disjoint supports p0=e0,q0=e1,s0=e2 and p1,q1,s1 with outside components (index 3)?
import z3, itertools, random, sys, time
import numpy as np
def tensor(r,p,p1,q1,s1,i=0,j=1,k=2):
    T=np.zeros((r,r,r),dtype=int)
    for l in range(r): T[l,l,l]=1
    for l in range(r):
        T[l,j,k]-=p1[l]; T[i,l,k]-=q1[l]; T[i,j,l]-=s1[l]
    return T%p
def Qge(T,q,p,timeout=300):
    r=T.shape[0]; s=z3.Solver(); s.set('timeout',timeout*1000); W=8
    def var(n): v=z3.BitVec(n,W); s.add(z3.ULT(v,p)); return v
    A=[[var(f'a{l}_{x}') for x in range(r)] for l in range(q)]
    B=[[var(f'b{l}_{x}') for x in range(r)] for l in range(q)]
    C=[[var(f'c{l}_{x}') for x in range(r)] for l in range(q)]
    cells=[(a,b,c,int(T[a,b,c])) for a,b,c in zip(*np.nonzero(T))]
    for l1,l2,l3 in itertools.product(range(q),repeat=3):
        acc=z3.BitVecVal(0,W)
        for a,b,c,v in cells:
            t=z3.URem(A[l1][a]*B[l2][b],p); t=z3.URem(t*C[l3][c],p); t=z3.URem(t*v,p); acc=z3.URem(acc+t,p)
        s.add(acc==(1 if l1==l2==l3 else 0))
    return s.check()
p=int(sys.argv[1]); rng=random.Random(int(sys.argv[2])); n=int(sys.argv[3])
for t in range(n):
    p1,q1,s1=[[rng.randrange(p) for _ in range(4)] for _ in range(3)]
    p1[3]=q1[3]=s1[3]=rng.randrange(1,p)
    T=tensor(4,p,p1,q1,s1); t0=time.time(); res=Qge(T,3,p)
    print(f"F{p} p1={p1} q1={q1} s1={s1}: Q>=3 {res} [{time.time()-t0:.0f}s]",flush=True)
