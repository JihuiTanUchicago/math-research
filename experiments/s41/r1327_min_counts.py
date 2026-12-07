# Low-order tails Tail_{v0}(C(psi, j+1)) for psi = min(Phi_1, Phi_2 - c) and max(...), Phi_i(U) = |E(U cap P_i)|, U subset of K, |K| = 8.
# The identity sum_r w(r) Tail([psi >= r]) = sum_j (Delta^j w)(1) Tail(C(psi, j+1)) holds for every integer psi >= 0 (Newton); the question
# is which j have nonzero tails. For a count statistic (t = 2) Tail_{v0}(C(Phi, j+1)) = 0 unless 2(j+1) >= v0.
import math, sys
k=8; masks=range(1<<k); pc=[bin(U).count('1') for U in masks]
def tail(G,v0):
    G=list(G)
    for i in range(k):
        for U in masks:
            if U>>i&1: G[U]-=G[U^(1<<i)]
    return sum(G[U] for U in masks if pc[U]>=v0)
def phi(P,U): s=sum(1 for i in P if U>>i&1); return s*(s-1)//2
cases=[("P1={0..6},P2={1..7}",set(range(7)),set(range(1,8))),("P1={0..5},P2={2..7}",set(range(6)),set(range(2,8))),
       ("P1={0..3},P2={4..7}",set(range(4)),set(range(4,8))),("P1=P2=K",set(range(8)),set(range(8)))]
for v0 in [5,7]:
    print(f"v0={v0}: first j with nonzero Tail(C(stat, j+1)); count stats need 2(j+1) >= v0, i.e. j >= {math.ceil(v0/2)-1}")
    for name,P1,P2 in cases:
        F1=[phi(P1,U) for U in masks]; F2=[phi(P2,U) for U in masks]
        for c in [0,2,5]:
            for op in ["min","max"]:
                psi=[(min if op=="min" else max)(F1[U],F2[U]-c) for U in masks]
                psi=[max(x,0) for x in psi]
                tl=[tail([math.comb(psi[U],j+1) for U in masks],v0) for j in range(6)]
                print(f"  {name} {op}(Phi1, Phi2-{c}) clipped at 0: tails j=0..5: {tl}")

# growth of the j = 0 tail |Tail_{v0}(psi)| with |K| (psi = min(Phi_1, Phi_2 - c), P_1 = K minus last vertex, P_2 = K minus first vertex)
if len(sys.argv)>1:
  for kk in [8,10,12,14,16]:
    k=kk; masks=range(1<<k); pc=[bin(U).count('1') for U in masks]
    P1=set(range(k-1)); P2=set(range(1,k)); P1h=set(range(k//2)); P2h=set(range(k//2,k))
    F1=[phi(P1,U) for U in masks]; F2=[phi(P2,U) for U in masks]; G1=[phi(P1h,U) for U in masks]; G2=[phi(P2h,U) for U in masks]
    out=[]
    for v0 in [5,7]:
        for c in [2,5]:
            out.append((v0,c,tail([max(min(F1[U],F2[U]-c),0) for U in masks],v0),tail([max(min(G1[U],G2[U]-c),0) for U in masks],v0)))
    print(f"|K|={k}: (v0, c, Tail overlap, Tail disjoint halves):",out)

# check of the closed formula Tail_{v0}(f) = f(K) + sum_{|V| < v0} (-1)^(v0-|V|) C(k-|V|-1, v0-|V|-1) f(V)
if len(sys.argv)>2:
    import random; rng=random.Random(1327); k=10; masks=range(1<<k); pc=[bin(U).count('1') for U in masks]; ok=True
    for _ in range(20):
        f=[rng.randint(-50,50) for U in masks]; v0=rng.randint(2,8)
        rhs=f[(1<<k)-1]+sum((-1)**(v0-pc[V])*math.comb(k-pc[V]-1,v0-pc[V]-1)*f[V] for V in masks if pc[V]<v0)
        ok&=(tail(f,v0)==rhs)
    print("closed tail formula on 20 random f, |K| = 10:",ok)
