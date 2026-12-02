# Analytic rank of the R138 tensor A over F_p (p = 3,5,7,11,13,17) as an estimate of GR(A) over Fbar_p.
# If GR(A) = 3 then Q(A) <= 3 over that field (Q <= GR), while W (+) A >= <5> always.
import numpy as np, itertools, math, sys
exec(open('r630_gr.py').read().split('cases=[]')[0])
u=[1,0,0,0,0]; v=[1,0,1,1,1]; up=[0,0,1,0,1]; vp=[0,1,1,0,1]; w=[0,0,1,1,1]; wp=[0,1,0,1,0]
S=np.einsum('i,j,k->ijk',u,up,w)+np.einsum('i,j,k->ijk',u,vp,wp)+np.einsum('i,j,k->ijk',v,up,wp)
A=-S
for i in range(5): A[i,i,i]+=1
def countA(T,p):
    X=np.array(list(itertools.product(range(p),repeat=5)),dtype=np.int64)
    tot=0
    for ch in range(0,len(X),200000):
        Xc=X[ch:ch+200000]
        Ms=np.einsum('na,abc->ncb',Xc,T%p)%p   # rows c, cols b
        rk=batch_rank(Ms,p)
        tot+=sum(p**(5-int(r)) for r in rk)
    return tot
for p in [int(x) for x in sys.argv[1:]]:
    c=countA(A,p); print(f"p={p}: AR = {10-math.log(c,p):.4f}",flush=True)
