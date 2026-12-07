# Duplicated gates. Inputs: J copies of one gate g (P_X = q, P_Y = q + a) and m copies of an independent gate h (q, q + b);
# remainder R = MAJ of all J + m inputs (J + m odd). Approximators 0. Three computations:
#  (T) true game with perfectly correlated copies: v(S) = adv(R(inputs in S kept, others 0)); individual Shapley charges (exact);
#  (Q) quotient (Owen coalitional) game with two players {g-group, h-group}: Shapley of the 2-player game;
#  (I) the independent-gate first-order formula of R418/R420 applied as if the J + m inputs were independent.
import numpy as np, itertools, math
from functools import lru_cache
q,a,b=0.5,0.01,0.002
def adv_of(fun):   # fun(gval, hval) -> R value; g, h independent Bernoullis
    out=0.0
    for gv in (0,1):
        for hv in (0,1):
            py=(q+a if gv else 1-q-a)*(q+b if hv else 1-q-b); px=(q if gv else 1-q)*(q if hv else 1-q)
            out+=(py-px)*fun(gv,hv)
    return out
def maj(vals): return int(sum(vals)*2>len(vals))
print("J copies of g, m copies of h, R = MAJ(all); a = 0.01 (g), b = 0.002 (h), q = 1/2")
for (J,m) in [(1,0),(3,0),(5,0),(9,0),(2,1),(4,1),(6,3),(8,1)]:
    P=J+m; players=list(range(P)); isg=[i<J for i in players]
    def v(S):
        S=set(S); return adv_of(lambda gv,hv: maj([ (gv if isg[i] else hv) if i in S else 0 for i in players]+[0]*0) if True else 0)
    # NOTE: replaced inputs are 0 but still counted in the majority denominator (the remainder's arity is fixed)
    def vfix(S):
        S=set(S); return adv_of(lambda gv,hv: int(sum((gv if isg[i] else hv) for i in S)*2>P))
    phi=np.zeros(P)
    for i in players:
        others=[j for j in players if j!=i]
        for r in range(P):
            for S in itertools.combinations(others,r):
                w=math.factorial(r)*math.factorial(P-1-r)/math.factorial(P)
                phi[i]+=w*(vfix(S+(i,))-vfix(S))
    tot=vfix(tuple(players))
    # quotient game, players G (all g copies) and H (all h copies)
    vq=lambda Gin,Hin: adv_of(lambda gv,hv: int(((gv*J if Gin else 0)+(hv*m if Hin else 0))*2>P))
    phiG=0.5*(vq(1,0)-vq(0,0))+0.5*(vq(1,1)-vq(0,1)); phiH=tot-phiG
    # independent-gate formula (R418 exact product formula) on P independent inputs with means q, q + a or q + b
    tn,tw=np.polynomial.legendre.leggauss(32); tn=(tn+1)/2; tw=tw/2
    def Rt(x):  # multilinear extension of MAJ_P at x (P <= 12): enumerate
        s=0.0
        for c in range(2**P):
            bits=[(c>>j)&1 for j in range(P)]
            if sum(bits)*2>P:
                w=1.0
                for j in range(P): w*= x[j] if bits[j] else 1-x[j]
                s+=w
        return s
    def d1(x,i):
        x1=list(x); x0=list(x); x1[i]=1; x0[i]=0; return Rt(x1)-Rt(x0)
    qv=np.full(P,q); av=np.array([a if isg[i] else b for i in players])
    phiI=np.array([sum(w*((qv[i]+av[i])*d1(t*(qv+av),i)-qv[i]*d1(t*qv,i)) for t,w in zip(tn,tw)) for i in players])
    totI=Rt(qv+av)-Rt(qv); qInf=sum(qv[i]*d1(qv,i) for i in players)
    print(f"  J={J} m={m}: TRUE total={tot:.5f} sum|phi|={np.abs(phi).sum():.5f} (g-group {phi[:J].sum():.5f}, h-group {phi[J:].sum():.5f}); "
          f"QUOTIENT phi_G={phiG:.5f} phi_H={phiH:.5f}; INDEP total={totI:.5f} sum|phi|={np.abs(phiI).sum():.5f} sum q Inf={qInf:.3f}")
