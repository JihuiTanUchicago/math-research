# Chow rank <= r over F_p for block-trilinear cubic f_T (z3, integer mod p via bitvectors)
import z3, itertools, sys, time, random
def chow_le(dims,T,r,p,timeout=240):
    n=sum(dims); off=[0,dims[0],dims[0]+dims[1]]; s=z3.Solver(); s.set('timeout',timeout*1000); W=10
    L=[[[z3.BitVec(f'L{i}_{j}_{v}',W) for v in range(n)] for j in range(3)] for i in range(r)]
    for i in range(r):
        for j in range(3):
            for v in range(n): s.add(z3.ULT(L[i][j][v],p))
    target={}
    for (a,b,c),val in T.items(): target[tuple(sorted((a+off[0],b+off[1],c+off[2])))]=val%p
    for m in itertools.combinations_with_replacement(range(n),3):
        acc=z3.BitVecVal(0,W)
        for i in range(r):
            for perm in set(itertools.permutations(m)):
                t=z3.URem(L[i][0][perm[0]]*L[i][1][perm[1]],p); t=z3.URem(t*L[i][2][perm[2]],p); acc=z3.URem(acc+t,p)
        s.add(acc==target.get(m,0))
    return s.check()
W={(1,0,0):1,(0,1,0):1,(0,0,1):1}
for p in [3,5,7]:
    t=time.time(); print(f"W over F{p}: Chow<=2 ? {chow_le([2,2,2],W,2,p)} [{time.time()-t:.0f}s]",flush=True)
