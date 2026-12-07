# Mean shift of closed-walk counts tr(A^3) = 6 #triangles and tr(A^4) = 8 #C4 + 2 sum_v d_v^2 - 2 #E between the planted law
# (G(n, p') + K_k, p' density-matched to p) and the null G(n, p), computed EXACTLY by linearity (type counts by number of vertices in K),
# and compared with the spread of the same statistic under the density mixture p ~ U[p, p + Delta] (Delta * d E / dp).
# Proxy for the best threshold advantage: |Delta mean| / (Delta * dE/dp); compare with the edge-count scale C(k,2)(1-p)/(Delta N).
from math import comb, log
def stats(n,k,p,planted):
    # expected #E, #triangles, #C4, sum d^2 under G(n, p) (+ E(K) if planted), K = first k vertices
    def P(ein,eout):  # prob that ein pairs inside K and eout pairs outside are all present
        return (1.0 if planted else p**ein)*p**eout
    N=n*(n-1)/2
    E=sum(comb(k,j)*comb(n-k,2-j)*(P(1,0) if j==2 else P(0,1)) for j in range(3))
    # triangles: j vertices in K: pairs inside K = C(j,2), outside = 3 - C(j,2)
    T=sum(comb(k,j)*comb(n-k,3-j)*P(comb(j,2),3-comb(j,2)) for j in range(4))
    # 4-cycles on a 4-set with j in K: 3 cycles per 4-set; pairs of a cycle inside K depend on arrangement: count by enumeration
    import itertools
    C4=0.0
    for j in range(5):
        # vertices 0..j-1 in K; enumerate the 3 cycles of K4 on {0,1,2,3}
        cyc=[[(0,1),(1,2),(2,3),(0,3)],[(0,2),(2,1),(1,3),(0,3)],[(0,1),(1,3),(3,2),(0,2)]]
        s=0.0
        for c in cyc:
            ein=sum(1 for a,b in c if a<j and b<j); s+=P(ein,4-ein)
        C4+=comb(k,j)*comb(n-k,4-j)*s
    # sum_v d_v^2 = sum_v d_v + 2 * #cherries (paths of length 2) ; cherries: center v, two neighbours
    cher=0.0
    for inK in [True,False]:
        cnt=k if inK else n-k
        # neighbours u,w: number in K among them
        for j in range(3):
            if inK: ways=comb(k-1,j)*comb(n-k,2-j); ein=j
            else: ways=comb(k,j)*comb(n-k-1,2-j); ein=0
            cher+=cnt*ways*P(ein,2-ein)
    sumd2=2*E+2*cher
    return E,T,C4,sumd2
for n in [200,1000,5000,20000]:
    k=int(2*log(n,2))+2; p=0.5; Delta=0.1; N=n*(n-1)/2
    pp=p-(k*(k-1)/2)*(1-p)/N
    Ep,Tp,Cp,Sp=stats(n,k,pp,True); E0,T0,C0,S0=stats(n,k,p,False)
    h=1e-4; E1,T1,C1,S1=stats(n,k,p+h,False)
    tr3=(6*Tp-6*T0, 6*(T1-T0)/h); tr4=((8*Cp+2*Sp-2*Ep)-(8*C0+2*S0-2*E0), ((8*C1+2*S1-2*E1)-(8*C0+2*S0-2*E0))/h)
    edge=(k*(k-1)/2)*(1-p)/(Delta*N)
    print(f"n={n} k={k}: edge-count scale N*adv={edge*N:.4g}; tr(A^3): N*|dmean|/(Delta dE/dp)={N*abs(tr3[0])/(Delta*tr3[1]):.4g}; tr(A^4): {N*abs(tr4[0])/(Delta*tr4[1]):.4g}")
