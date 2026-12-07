# Order-(in)dependence of the differential charges of R415 (m = OR of J AND-of-spread-OR gates, approximators 0).
# For an order sigma, Delta_i(sigma) = (E_Y - E_X)[g_i AND NOT OR_{j after i in sigma} g_j]. Report the forward and reverse
# orders and the Shapley (order-averaged) charge phi_i = sum_S |S|!(J-1-|S|)!/J! (E_Y - E_X)[g_i AND NOT OR_S g_j]
# (S = gates replaced later); efficiency: sum_i phi_i = adv(m) - adv(A~) for every order average.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1374)
n=int(sys.argv[1]); M=int(sys.argv[2]); J=4; k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
# unequal gates: family sizes scaled so that P_X[f] differs by gate
scales=[0.5,1.0,1.5,2.0]
FE=[]; off=0
for j in range(J):
    for _ in range(2):
        mf=int(round(scales[j]*math.log(2)/p**3)); FE.append(np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[off:off+mf]])); off+=mf
subsets={i:[S for r in range(J) for S in itertools.combinations([j for j in range(J) if j!=i],r)] for i in range(J)}
cnt={law:{(i,S):0 for i in range(J) for S in subsets[i]} for law in "XY"}; mcount={"X":0,"Y":0}
B=10000
for law in "XY":
    for _ in range(M//B):
        G=rng.random((B,len(E)))<p
        if law=="Y":
            for t in range(B):
                K=sorted(rng.choice(n,k,replace=False))
                for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
        f=[(G[:,fe[:,0]]&G[:,fe[:,1]]&G[:,fe[:,2]]).any(1) for fe in FE]
        g=[f[2*j]&f[2*j+1] for j in range(J)]
        mcount[law]+=int(np.any(g,axis=0).sum())
        for i in range(J):
            for S in subsets[i]:
                rest=np.zeros(B,bool)
                for j in S: rest|=g[j]
                cnt[law][(i,S)]+=int((g[i]&~rest).sum())
D=lambda i,S:(cnt["Y"][(i,S)]-cnt["X"][(i,S)])/M
tot=(mcount["Y"]-mcount["X"])/M
print(f"n={n} M={M} family scales {scales}; adv(m)-adv(A~)={tot:+.4f} (s.e. diff about {math.sqrt(0.5/M):.4f})")
fw=[D(i,tuple(range(i+1,J))) for i in range(J)]; rv=[D(i,tuple(range(0,i))) for i in range(J)]
sh=[sum(math.factorial(len(S))*math.factorial(J-1-len(S))/math.factorial(J)*D(i,S) for S in subsets[i]) for i in range(J)]
for i in range(J):
    print(f"  gate {i+1} (scale {scales[i]}): forward {fw[i]:+.4f}  reverse {rv[i]:+.4f}  Shapley {sh[i]:+.4f}  context-free {D(i,()):+.4f}")
print(f"  sums: forward {sum(fw):+.4f} (abs {sum(map(abs,fw)):.4f}), reverse {sum(rv):+.4f} (abs {sum(map(abs,rv)):.4f}), Shapley {sum(sh):+.4f} (abs {sum(map(abs,sh)):.4f}), context-free abs {sum(abs(D(i,())) for i in range(J)):.4f}")
