# Closed forms (Lemma SHF): for m = OR_j g_j with approximators 0,  phi_i = (E_Y - E_X)[ g_i / N ]  (N = sum_j g_j, 0/0 = 0);
# for m = AND_j g_j with approximators 1, phi_i = -(E_Y - E_X)[ (1 - g_i) / Z ]  (Z = sum_j (1 - g_j)).
# Check against the subset-sum definition (r1374) and test a 'credit-stealing' instance: one or two signal gates
# (AND of spread triangle ORs) plus null-ish gates (ORs of random edge sets, tiny advantage, P_X about q).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1375)
n=int(sys.argv[1]); M=int(sys.argv[2]); k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
def tri_fam(off,mf): return np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[off:off+mf]])
mf=int(round(math.log(2)/p**3))
signal=[(tri_fam(0,mf),tri_fam(mf,mf)),(tri_fam(2*mf,mf),tri_fam(3*mf,mf))]
qnull=float(sys.argv[3]) if len(sys.argv)>3 else 0.5; Jnull=int(sys.argv[4]) if len(sys.argv)>4 else 6
me=int(round(math.log(1/(1-qnull))/p))   # OR of me random edges has P_X about qnull
nulls=[rng.choice(len(E),me,replace=False) for _ in range(Jnull)]
B=10000; J=2+Jnull
S={law:{"or":np.zeros(J),"and":np.zeros(J),"m_or":0,"m_and":0,"sub":{}} for law in "XY"}
def sample(planted,B):
    G=rng.random((B,len(E)))<p
    if planted:
        for t in range(B):
            K=sorted(rng.choice(n,k,replace=False))
            for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
    return G
for law in "XY":
    for _ in range(M//B):
        G=sample(law=="Y",B)
        g=[]
        for (F1,F2) in signal:
            f1=(G[:,F1[:,0]]&G[:,F1[:,1]]&G[:,F1[:,2]]).any(1); f2=(G[:,F2[:,0]]&G[:,F2[:,1]]&G[:,F2[:,2]]).any(1); g.append(f1&f2)
        for ne in nulls: g.append(G[:,ne].any(1))
        g=np.array(g,dtype=float); N=g.sum(0); Z=(1-g).sum(0)
        S[law]["or"]+=np.where(N>0,g/np.maximum(N,1),0).sum(1)
        S[law]["and"]+=np.where(Z>0,(1-g)/np.maximum(Z,1),0).sum(1)
        S[law]["m_or"]+=int((N>0).sum()); S[law]["m_and"]+=int((Z==0).sum())
        if J<=4:   # subset-sum check
            for i in range(J):
                others=[j for j in range(J) if j!=i]
                for r in range(J):
                    for Ssub in itertools.combinations(others,r):
                        rest=g[list(Ssub)].sum(0)>0 if Ssub else np.zeros(B,bool)
                        S[law]["sub"][(i,Ssub)]=S[law]["sub"].get((i,Ssub),0)+int(((g[i]>0)&~rest).sum())
phi_or=(S["Y"]["or"]-S["X"]["or"])/M; tot_or=(S["Y"]["m_or"]-S["X"]["m_or"])/M
phi_and=-(S["Y"]["and"]-S["X"]["and"])/M; tot_and=(S["Y"]["m_and"]-S["X"]["m_and"])/M
print(f"n={n} M={M} J={J} (2 signal AND-gates, {Jnull} null edge-ORs with P_X about {qnull}, {me} edges each); s.e. diff about {math.sqrt(0.5/M):.4f}")
print("  OR shape : phi =",np.round(phi_or,4)," sum =",round(phi_or.sum(),4)," total =",round(tot_or,4)," sum|phi| =",round(np.abs(phi_or).sum(),4))
print("  AND shape: phi =",np.round(phi_and,4)," sum =",round(phi_and.sum(),4)," total =",round(tot_and,4)," sum|phi| =",round(np.abs(phi_and).sum(),4))
if J<=4:
    D=lambda i,Ss:(S["Y"]["sub"][(i,Ss)]-S["X"]["sub"][(i,Ss)])/M
    sh=[sum(math.factorial(len(Ss))*math.factorial(J-1-len(Ss))/math.factorial(J)*D(i,Ss) for r in range(J) for Ss in itertools.combinations([j for j in range(J) if j!=i],r)) for i in range(J)]
    print("  subset-sum Shapley (OR shape):",np.round(sh,4))
