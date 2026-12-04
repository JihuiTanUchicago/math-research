# Exact SAT search over F_2 for a restriction of <n,n,n> to <q> with rank-one X_i = a_i b_i^T, Z_j = c_j d_j^T:
# N_ij = X_i^T Z_j = (a_i . c_j) b_i d_j^T, beta: M_n -> F_2^q with beta(N_ij) = delta_ij e_i.
import sys, itertools, time
from pysat.solvers import Cadical153
n=int(sys.argv[1]); q=int(sys.argv[2]); T=int(sys.argv[3]) if len(sys.argv)>3 else 500
cnt=[0]
def new(): cnt[0]+=1; return cnt[0]
cl=[]
def AND(xs):
    y=new()
    for x in xs: cl.append([-y,x])
    cl.append([y]+[-x for x in xs]); return y
def XOR2(x,y):
    z=new(); cl.extend([[-z,x,y],[-z,-x,-y],[z,-x,y],[z,x,-y]]); return z
def XORsum(xs,val):
    acc=xs[0]
    for x in xs[1:]: acc=XOR2(acc,x)
    cl.append([acc] if val else [-acc])
a=[[new() for _ in range(n)] for _ in range(q)]; b=[[new() for _ in range(n)] for _ in range(q)]
c=[[new() for _ in range(n)] for _ in range(q)]; d=[[new() for _ in range(n)] for _ in range(q)]
beta=[[new() for _ in range(n*n)] for _ in range(q)]
for i in range(q):
    for v in (a[i],b[i],c[i],d[i]): cl.append(list(v))  # nonzero
p={}
for i in range(q):
    for j in range(q):
        ts=[AND([a[i][G],c[j][G]]) for G in range(n)]
        acc=ts[0]
        for t in ts[1:]: acc=XOR2(acc,t)
        p[(i,j)]=acc
for i in range(q):
    for j in range(q):
        w=[AND([b[i][r],d[j][cc],p[(i,j)]]) for r in range(n) for cc in range(n)]
        for k in range(q):
            terms=[AND([beta[k][m],w[m]]) for m in range(n*n)]
            XORsum(terms, 1 if (i==j==k) else 0)
# symmetry breaking: GL_n on the G index (a -> g a, c -> g^{-T} c) fixes a_0 = e_0; GL_n on b and on d fix b_0 = d_0 = e_0
for v,first in ((a[0],0),(b[0],0),(d[0],0)):
    for r in range(n): cl.append([v[r]] if r==first else [-v[r]])
print("vars",cnt[0],"clauses",len(cl),flush=True)
SOLVER=sys.argv[4] if len(sys.argv)>4 else 'cadical'
from pysat.solvers import Solver
s=Solver(name=SOLVER,bootstrap_with=cl)
import threading
timer=threading.Timer(T, lambda: s.interrupt()); timer.start()
t0=time.time(); r=s.solve_limited(expect_interrupt=True); timer.cancel()
print("result",r,"time %.1f"%(time.time()-t0),flush=True)
if r:
    m=set(l for l in s.get_model() if l>0)
    val=lambda v:[int(x in m) for x in v]
    for i in range(q): print(i,"a",val(a[i]),"b",val(b[i]),"c",val(c[i]),"d",val(d[i]))
    for k in range(q): print("beta",k,val(beta[k]))
