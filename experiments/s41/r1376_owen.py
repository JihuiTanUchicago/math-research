# Owen multilinear form of Shapley charges (Lemma OWEN): gates g_1..g_J (approximators 0) feed a monotone remainder R.
#   phi_i = (E_Y - E_X)[ g_i T_i(g_{-i}) ],  T_i(g_{-i}) = Int_0^1 dR~/dx_i (t g_{-i}) dt  (R~ multilinear extension),
#   I_i(R) = E_X[T_i],  a_i = adv(g_i).  First-order candidate bound: sum |phi| <= 2 sum a_i I_i (from the OR case, R417).
# Instance: n = 60, k = 6, threshold density; 6 AND-of-spread-triangle-OR gates in 3 blocks B_b = g_(2b) OR g_(2b+1);
# R = MAJ(B_1, B_2, B_3) (2-of-3) and, for comparison, R = OR and R = AND of the blocks. Exact T_i from the 64-pattern table.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1376)
n=int(sys.argv[1]); M=int(sys.argv[2]); k=6; p=n**(-2/(k-1)); J=6
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
scales=[float(x) for x in (sys.argv[3].split(",") if len(sys.argv)>3 else ["1"]*6)]
FE=[]; off=0
for j in range(J):
    for _ in range(2):
        mf=max(1,int(round(scales[j]*math.log(2)/p**3))); FE.append(np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[off:off+mf]])); off+=mf
hist={"X":np.zeros(2**J),"Y":np.zeros(2**J)}
B=10000
for law in "XY":
    for _ in range(M//B):
        G=rng.random((B,len(E)))<p
        if law=="Y":
            for t in range(B):
                K=sorted(rng.choice(n,k,replace=False))
                for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
        f=[(G[:,fe[:,0]]&G[:,fe[:,1]]&G[:,fe[:,2]]).any(1) for fe in FE]
        code=np.zeros(B,int)
        for j in range(J): code|=((f[2*j]&f[2*j+1]).astype(int)<<j)
        hist[law]+=np.bincount(code,minlength=2**J)
PX=hist["X"]/M; PY=hist["Y"]/M
def blocks(x): return [x[0]|x[1], x[2]|x[3], x[4]|x[5]]
Rs={"MAJ":lambda x: int(sum(blocks(x))>=2), "OR":lambda x: int(any(blocks(x))), "AND":lambda x: int(all(blocks(x)))}
tn,tw=np.polynomial.legendre.leggauss(24); tn=(tn+1)/2; tw=tw/2
bits=lambda c:[(c>>j)&1 for j in range(J)]
for name,R in Rs.items():
    T=np.zeros((J,2**J))
    for c in range(2**J):
        g=bits(c)
        for i in range(J):
            others=[j for j in range(J) if j!=i and g[j]]
            val=0.0
            for t,w in zip(tn,tw):
                s=0.0
                for r in range(len(others)+1):
                    for S in itertools.combinations(others,r):
                        x=[0]*J
                        for j in S: x[j]=1
                        x1=x.copy(); x1[i]=1
                        s+=t**r*(1-t)**(len(others)-r)*(R(x1)-R(x))
                val+=w*s
            T[i,c]=val
    gi=np.array([[bits(c)[i] for c in range(2**J)] for i in range(J)])
    phi=(gi*T)@(PY-PX); a=gi@(PY-PX); I=T@PX
    tot=sum((PY[c]-PX[c])*R(bits(c)) for c in range(2**J))
    print(f"n={n} M={M} R={name}: total={tot:+.4f} sum phi={phi.sum():+.4f} sum|phi|={np.abs(phi).sum():.4f} bound 2 sum a_i I_i={2*(a*I).sum():.4f}  (s.e. diff ~{math.sqrt(0.5/M):.4f})")
    print("    phi =",np.round(phi,4)," a =",np.round(a,4)," I =",np.round(I,3))

# Corrected first-order bound (independent gates): |phi_i| <= a_i Int dR~/dx_i(t q) dt + q_i sum_j a_j Int t |d2R~/dx_i dx_j (t q)| dt
# => sum|phi| <= sum_j a_j W_j,  W_j = Ibar_j + sum_i q_i Int t |d2R~_ij(t q)| dt.   q = P_X marginals, a = advantages.
def Rt(R,x):
    s=0.0
    for c in range(2**J):
        b=bits(c); w=1.0
        for j in range(J): w*= x[j] if b[j] else 1-x[j]
        s+=w*R(b)
    return s
def d1(R,x,i):
    x1=list(x); x0=list(x); x1[i]=1; x0[i]=0; return Rt(R,x1)-Rt(R,x0)
def d2(R,x,i,j):
    out=0.0
    for vi,si in ((1,1),(0,-1)):
        for vj,sj in ((1,1),(0,-1)):
            y=list(x); y[i]=vi; y[j]=vj; out+=si*sj*Rt(R,y)
    return out
gi=np.array([[bits(c)[i] for c in range(2**J)] for i in range(J)])
q=gi@PX; a=gi@(PY-PX)
for name,R in Rs.items():
    W=np.zeros(J)
    tq=[[t*qq for qq in q] for t in tn]
    for j in range(J):
        Ib=sum(w*d1(R,x,j) for x,w in zip(tq,tw))
        inter=sum(q[i]*sum(w*t*abs(d2(R,x,i,j)) for x,t,w in zip(tq,tn,tw)) for i in range(J) if i!=j)
        W[j]=Ib+inter
    # recompute phi for the comparison
    T=None
    print(f"  R={name}: corrected bound sum a_j W_j = {(a*W).sum():.4f}; W = {np.round(W,3)}")
