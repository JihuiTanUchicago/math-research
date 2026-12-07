# C1321 test instance. n = 24, k = 6, p = n^(-2/(k-1)) (threshold density), l = 3 (triangle indicators).
# F1, F2, F3: disjoint random families of 3-sets, each of size m with m p^3 about ln 2 (P[f_i] about 1/2).
# Gate g = f1 AND f2: all unions have 6 > l vertices, so the approximator is 0; one-sided error under Y = P_Y[g].
# Differential telescoping (one gate): adv(m) - adv(A~) = (E_Y - E_X)[R(g) - R(0)], R the monotone rest of the circuit.
#   R = identity: Delta = adv(g); R(x) = x OR f3: Delta = (E_Y - E_X)[g AND NOT f3].
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1372)
n=int(sys.argv[2]) if len(sys.argv)>2 else 24; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1]) if len(sys.argv)>1 else 400000
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
m=int(round(math.log(2)/p**3))
F=[allT[i*m:(i+1)*m] for i in range(3)]
def tri_edges(T): a,b,c=T; return [eid[(a,b)],eid[(a,c)],eid[(b,c)]]
FE=[np.array([tri_edges(T) for T in Fi]) for Fi in F]
def evalf(G,fe): return G[:,fe[:,0]]&G[:,fe[:,1]]&G[:,fe[:,2]]
def sample(planted,B):
    G=rng.random((B,len(E)))<p
    if planted:
        for t in range(B):
            K=rng.choice(n,k,replace=False)
            for a,b in itertools.combinations(sorted(K),2): G[t,eid[(a,b)]]=True
    return G
acc={key:{"X":0,"Y":0} for key in ["f1","f2","f3","g","gnot3","out"]}
B=20000
for law in ("X","Y"):
    for _ in range(M//B):
        G=sample(law=="Y",B)
        f=[evalf(G,fe).any(1) for fe in FE]
        g=f[0]&f[1]
        for key,val in (("f1",f[0]),("f2",f[1]),("f3",f[2]),("g",g),("gnot3",g&~f[2]),("out",g|f[2])):
            acc[key][law]+=int(val.sum())
print(f"n={n} k={k} p={p:.4f} m={m} per family, M={M} per law (s.e. of a difference about {math.sqrt(0.5/M):.4f})")
for key,lab in (("f1","f1"),("f2","f2"),("f3","f3"),("g","g = f1 AND f2 (= one-sided error, approximator 0)"),("gnot3","g AND NOT f3 (error propagated through R = x OR f3)"),("out","(f1 AND f2) OR f3")):
    px=acc[key]["X"]/M; py=acc[key]["Y"]/M
    print(f"  {lab:55s} P_X={px:.4f} P_Y={py:.4f} adv={py-px:+.4f}")
