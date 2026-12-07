# C1321' record computation: 2-level circuit m = OR_{j=1..J} (f_{2j-1} AND f_{2j}) on the R414 instance
# (k = 6, p = n^(-2/(k-1)), l = 3, disjoint spread triangle families with P_X[f] about 1/2). Every AND gate has approximator 0.
# Telescoping in the order g_1..g_J: m_i = OR_{j > i} g_j, Delta_i = (E_Y - E_X)[g_i AND NOT m_i], sum_i Delta_i = adv(m) - adv(0).
# Context-free charge: adv(g_i); remainder sensitivity: P[m_i = 0] under X and Y.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1373)
n=int(sys.argv[1]); M=int(sys.argv[2]); J=int(sys.argv[3]) if len(sys.argv)>3 else 4
k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mfam=int(round(math.log(2)/p**3))
FE=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[i*mfam:(i+1)*mfam]]) for i in range(2*J)]
def sample(planted,B):
    G=rng.random((B,len(E)))<p
    if planted:
        for t in range(B):
            K=sorted(rng.choice(n,k,replace=False))
            for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
    return G
keys=[f"g{i}" for i in range(J)]+[f"d{i}" for i in range(J)]+[f"s{i}" for i in range(J)]+["m"]
acc={law:{key:0 for key in keys} for law in "XY"}
B=10000
for law in "XY":
    for _ in range(M//B):
        G=sample(law=="Y",B)
        f=[(G[:,fe[:,0]]&G[:,fe[:,1]]&G[:,fe[:,2]]).any(1) for fe in FE]
        g=[f[2*j]&f[2*j+1] for j in range(J)]
        for i in range(J):
            rest=np.zeros(B,bool)
            for j in range(i+1,J): rest|=g[j]
            acc[law][f"g{i}"]+=int(g[i].sum()); acc[law][f"d{i}"]+=int((g[i]&~rest).sum()); acc[law][f"s{i}"]+=int((~rest).sum())
        mm=np.zeros(B,bool)
        for j in range(J): mm|=g[j]
        acc[law]["m"]+=int(mm.sum())
P=lambda law,key: acc[law][key]/M
print(f"n={n} k={k} p={p:.4f} family size {mfam}, J={J} AND gates, M={M} per law (s.e. of a difference about {math.sqrt(0.5/M):.4f})")
sD=0; sG=0
for i in range(J):
    D=P("Y",f"d{i}")-P("X",f"d{i}"); Ag=P("Y",f"g{i}")-P("X",f"g{i}")
    sD+=abs(D); sG+=abs(Ag)
    print(f"  gate {i+1}: Delta_i={D:+.4f}  context-free adv(g_i)={Ag:+.4f}  P[R_i sensitive] X={P('X',f's{i}'):.3f} Y={P('Y',f's{i}'):.3f}")
am=P("Y","m")-P("X","m")
print(f"  adv(m) - adv(A~) = {am:+.4f};  sum |Delta_i| = {sD:.4f};  sum |adv(g_i)| = {sG:.4f}")
