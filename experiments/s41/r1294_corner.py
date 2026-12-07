# (A) Polynomial-times-geometric threshold weights: sum_r r^D lambda^(r-1) A(m, r, s) has order (lambda-1)^(s-1-D) (exact rationals).
# (B) One gate with d = 2 base statistics: [Psi_1 + Psi_2 + psi_1 + psi_2 >= theta], weights lambda^psi_1 mu^psi_2 on [-B, B]^2.
#     The gate is a threshold of the single statistic Phi = Psi_1 + Psi_2 with pushforward weight W(z) = sum_{psi_1 + psi_2 = z} lambda^psi_1 mu^psi_2,
#     which is geometric x (line length): linear in z near the corners of the box. Fitted exponent of the tail for theta in the middle
#     range vs near a corner.
from math import comb, ceil, log10
from fractions import Fraction as Fr
import itertools, random
def A(m,r,s): return sum(comb(m,j)*(-1)**(j-r)*comb(j-1,r-1) for j in range(max(s,r),m+1))
print("(A)")
for m,s in [(10,4),(12,6)]:
    for D in [0,1,2]:
        v=[]
        for e in [Fr(1,1000),Fr(1,10000)]:
            lam=1+e; v.append(abs(sum(Fr(r)**D*lam**(r-1)*A(m,r,s) for r in range(1,m+1))))
        print(f"m={m} s={s} D={D}: fitted exponent {log10(v[0]/v[1]):.3f}, predicted s-1-D = {s-1-D}")
print("(B)")
rng=random.Random(1294); k_=7; K=list(range(k_)); subs=[frozenset(U) for j in range(k_+1) for U in itertools.combinations(K,j)]
m1=[frozenset(rng.sample(K,2)) for _ in range(5)]; m2=[frozenset(rng.sample(K,2)) for _ in range(5)]
Phi={U:sum(1 for x in m1 if x<=U)+sum(1 for x in m2 if x<=U) for U in subs}
def tail(G,v0):
    return sum(sum((-1)**(len(U)-len(V))*G[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j)) for U in subs if len(U)>=v0)
B=20
for label,theta in [("middle (theta = 0)",0),("corner (theta = 2B - 3)",2*B-3),("far corner (theta = -2B + 3)",-2*B+3)]:
    for v0 in [5,7]:
        vals=[]
        for e in [Fr(1,1000),Fr(1,10000)]:
            lam=1+e; mu=1+2*e
            Wz={}
            for p1 in range(-B,B+1):
                for p2 in range(-B,B+1):
                    Wz[p1+p2]=Wz.get(p1+p2,0)+lam**p1*mu**p2
            G={U:sum(w for z,w in Wz.items() if Phi[U]+z>=theta) for U in subs}
            vals.append(abs(tail(G,v0)))
        ex=log10(vals[0]/vals[1]) if vals[1]!=0 else float('nan')
        print(f"{label} v0={v0}: fitted exponent {ex:.3f}; geometric prediction ceil(v0/2)-1 = {ceil(v0/2)-1}; linear-corner prediction {ceil(v0/2)-2}")
print("(C) Lemma DIFF: sum_r w_r A(m, r, s) = sum_{j >= s-1} (Delta^j w)_1 C(m, j+1)  (exact, random integer weights)")
ok=True
for trial in range(200):
    m=rng.randint(1,12); s=rng.randint(2,8); w=[rng.randint(-50,50) for _ in range(m)]
    lhs=sum(w[r-1]*A(m,r,s) for r in range(1,m+1))
    diffs=[w[:]]
    for j in range(1,m): diffs.append([diffs[-1][i+1]-diffs[-1][i] for i in range(len(diffs[-1])-1)])
    rhs=sum(diffs[j][0]*comb(m,j+1) for j in range(max(s-1,0),m))
    ok&=(lhs==rhs)
print("(C) 200 random instances:",ok)
