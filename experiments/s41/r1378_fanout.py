# (A) F215 check: flat OR of J leaves (read-once), one signal leaf (advantage a), J-1 null leaves: sum|phi| / sum a Inf(q).
# (B) Path-integrated influence identity sum_j q_j Ibar_j = R~(q) - R~(0)  (any monotone R).
# (C) Fan-out: leaves x_1..x_J (product laws, means q, q + a_j), R = OR over edges (i,j) of a random graph of x_i AND x_j.
#     Exact via 2^J enumeration: total, sum|phi|, sum a Inf(q), sum a Ibar, 2 max(a/q).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1378)
tn,tw=np.polynomial.legendre.leggauss(32); tn=(tn+1)/2; tw=tw/2
def weights(x):
    w=np.ones(1)
    for xj in x: w=np.concatenate([w*(1-xj), w*xj])   # bit j = (index >> j) & 1
    return w
def Rt(Rv,x): return weights(x)@Rv
def d1(Rv,x,i):
    x1=np.array(x,float); x0=x1.copy(); x1[i]=1; x0[i]=0; return Rt(Rv,x1)-Rt(Rv,x0)
def analyse(Rv,q,a):
    J=len(q); tot=Rt(Rv,q+a)-Rt(Rv,q)
    phi=np.array([sum(w*((q[i]+a[i])*d1(Rv,t*(q+a),i)-q[i]*d1(Rv,t*q,i)) for t,w in zip(tn,tw)) for i in range(J)])
    inf=np.array([d1(Rv,q,i) for i in range(J)]); Ib=np.array([sum(w*d1(Rv,t*q,i) for t,w in zip(tn,tw)) for i in range(J)])
    return tot,phi,inf,Ib
print("(A) flat OR, one signal leaf, a = 0.01, q = 0.5")
for J in (4,8,12,16):
    idx=np.arange(2**J); Rv=(idx>0).astype(float); q=np.full(J,0.5); a=np.zeros(J); a[0]=0.01
    tot,phi,inf,Ib=analyse(Rv,q,a)
    print(f"  J={J}: total={tot:.3e} sum|phi|={np.abs(phi).sum():.3e} sum a Inf={np.dot(a,inf):.3e} ratio={np.abs(phi).sum()/np.dot(a,inf):.1f}  sum q Ibar={np.dot(q,Ib):.4f} (R~(q)-R~(0)={Rt(Rv,q)-Rt(Rv,np.zeros(J)):.4f})  2max(a/q)={2*max(a/q):.3f}")
print("(C) OR over edges of a random graph G(J, rho) of (x_i AND x_j); a = 0.01 on half the leaves; q chosen with P_X[R] about 1/2")
J=14; idx=np.arange(2**J); bits=((idx[:,None]>>np.arange(J))&1).astype(bool)
for rho in (0.15,0.3,0.5,0.75,1.0):
    edges=[(i,j) for i,j in itertools.combinations(range(J),2) if rng.random()<rho]
    Rv=np.zeros(2**J,bool)
    for i,j in edges: Rv|=bits[:,i]&bits[:,j]
    Rv=Rv.astype(float)
    lo,hi=0.0,1.0
    for _ in range(40):
        mid=(lo+hi)/2
        if Rt(Rv,np.full(J,mid))<0.5: lo=mid
        else: hi=mid
    q=np.full(J,(lo+hi)/2); a=np.zeros(J); a[rng.choice(J,J//2,replace=False)]=0.01
    tot,phi,inf,Ib=analyse(Rv,q,a)
    print(f"  rho={rho:.2f} edges={len(edges)} q={q[0]:.3f}: total={tot:.3e} sum|phi|={np.abs(phi).sum():.3e} (neg {(phi<0).sum()}) sum a Inf={np.dot(a,inf):.3e} sum a Ibar={np.dot(a,Ib):.3e} 2max(a/q)={2*max(a/q):.3e} ratio|phi|/aInf={np.abs(phi).sum()/np.dot(a,inf):.2f} sum q Ibar={np.dot(q,Ib):.4f}")
