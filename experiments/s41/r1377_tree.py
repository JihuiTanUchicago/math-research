# Read-once remainders: balanced alternating AND/OR tree of depth d (bottom level AND), J = 2^d independent leaves,
# P_X[leaf] = q* (fixed point of x -> 1-(1-x^2)^2, q* = (sqrt5-1)/2), P_Y[leaf] = q* + a_j.
# Exact (product laws, multilinear): phi_i = Int_0^1 [(q_i+a_i) d_i R~(t(q+a)) - q_i d_i R~(t q)] dt  (d_i R~ does not depend on x_i),
# W_j = Ibar_j + sum_i q_i Int t |d2_ij R~(t q)| dt,  sens_j = d_j R~(q),  total = R~(q+a) - R~(q).
import numpy as np, math, sys
rng=np.random.default_rng(1377)
qs=(math.sqrt(5)-1)/2
tn,tw=np.polynomial.legendre.leggauss(48); tn=(tn+1)/2; tw=tw/2
def ops(d): return ['AND' if h%2==0 else 'OR' for h in range(d)]   # level h combines nodes of height h into height h+1
def forward(x,d):
    vals=[np.array(x,float)]
    for op in ops(d):
        v=vals[-1].reshape(-1,2)
        vals.append(v[:,0]*v[:,1] if op=='AND' else 1-(1-v[:,0])*(1-v[:,1]))
    return vals
def grads(x,d):
    vals=forward(x,d); J=len(x); g=np.ones(J)
    for h,op in enumerate(ops(d)):
        v=vals[h]; sib=v.reshape(-1,2)[:,::-1].reshape(-1)       # sibling value at level h for each node
        fac=sib if op=='AND' else 1-sib
        g*=np.repeat(fac,2**h)
    return g
def d2(x,d,i,j):
    if i==j: return 0.0
    vals=forward(x,d); h=int(math.floor(math.log2(i^j)))       # LCA combines at level h (children height h)
    def path(leaf,top):
        f=1.0
        for hh in range(top):
            v=vals[hh]; node=leaf>>hh; s=v[node^1]; f*= s if ops(d)[hh]=='AND' else 1-s
        return f
    up=1.0
    for hh in range(h+1,d):
        v=vals[hh]; node=i>>hh; s=v[node^1]; up*= s if ops(d)[hh]=='AND' else 1-s
    sign=1.0 if ops(d)[h]=='AND' else -1.0
    return up*sign*path(i,h)*path(j,h)
print("d, J, frac signal, total, sum phi, sum|phi|, sum a W, sum a sens, ratios sum|phi|/total, sumaW/total, sum a sens/total, max W")
for frac in (1.0,0.5,0.25):
    for d in range(2,11):
        J=2**d; a=np.zeros(J); idx=rng.choice(J,max(1,int(frac*J)),replace=False); a[idx]=0.01
        q=np.full(J,qs)
        tot=forward(q+a,d)[-1][0]-forward(q,d)[-1][0]
        phi=np.zeros(J)
        for t,w in zip(tn,tw):
            phi+=w*((q+a)*grads(t*(q+a),d)-q*grads(t*q,d))
        sens=grads(q,d)
        # W_j: symmetric point t*q, so |d2_ij| depends only on the LCA level; compute per level
        Ib=np.zeros(J)
        for t,w in zip(tn,tw): Ib+=w*grads(t*q,d)
        inter_level=[]
        for h in range(d):
            s=0.0
            for t,w in zip(tn,tw):
                s+=w*t*abs(d2(t*q,d,0,2**h))     # leaves 0 and 2^h have LCA at level h
            inter_level.append(s)
        W=Ib+qs*sum(2**h*inter_level[h] for h in range(d))
        sumaW=(a*W).sum(); sumas=(a*sens).sum()
        print(f"{d:2d} {J:5d} {frac:4.2f} tot={tot:.3e} sphi={phi.sum():.3e} s|phi|={np.abs(phi).sum():.3e} saW={sumaW:.3e} sas={sumas:.3e}  r_phi={np.abs(phi).sum()/tot:.2f} r_W={sumaW/tot:.2f} r_s={sumas/tot:.2f} maxW={W.max():.3f}")
