# Counterexample check over F3: H = {000,011,101,110} (intersecting, nu = 1).
import z3, itertools
def Qge(dims,cells,q,p):
    s=z3.Solver(); W=8
    M=[[[z3.BitVec(f'm{f}_{i}_{a}',W) for a in range(dims[f])] for i in range(q)] for f in range(len(dims))]
    for f in range(len(dims)):
        for i in range(q):
            for a in range(dims[f]): s.add(z3.ULT(M[f][i][a],p))
    for idx in itertools.product(range(q),repeat=len(dims)):
        acc=z3.BitVecVal(0,W)
        for c in cells:
            t=z3.BitVecVal(1,W)
            for f in range(len(dims)): t=z3.URem(t*M[f][idx[f]][c[f]],p)
            acc=z3.URem(acc+t,p)
        s.add(acc==(1 if len(set(idx))==1 else 0))
    r=s.check(); return r, (s.model() if r==z3.sat else None)
H=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
for p in [3,2]:
    print(f"F{p}: order-3 S (support H): Q>=2 ?", Qge([2,2,2],H,2,p)[0])
    cells=[e+(j,) for j,e in enumerate(H)]
    print(f"F{p}: order-4 T_H (private index): Q>=2 ?", Qge([2,2,2,4],cells,2,p)[0], flush=True)
