# Lemma TV: with the monotone coupling Y = N + E(K) and the telescoping m_0 = m, ..., m_S = A~ (all monotone circuits),
#   Delta_i = E[c_(i-1) - c_i],  c_i = m_i(Y) - m_i(N) in {0,1},   so  sum_i |Delta_i| <= E[#switches of c along i].
# One-directional replacements (every approximator <= the gate it replaces, or every one >=) give <= 2 switches.
# Instance: J AND gates of spread triangle ORs (n = 60, k = 6) under R = OR (R415); approximators: 0 (down) or 1 (up),
# in the order given by a direction pattern. Report the switch distribution and sum|Delta_i| vs total.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1399)
n=60; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1]); J=int(sys.argv[2])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mf=int(round(math.log(2)/p**3))
FE=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[i*mf:(i+1)*mf]]) for i in range(2*J)]
patterns={"all down (approx 0)":[0]*J,"alternating 0/1":[j%2 for j in range(J)],"all up (approx 1)":[1]*J}
for name,pat in patterns.items():
    sw=np.zeros(2*J+2); delta=np.zeros(J); tot=0.0; B=2000
    for _ in range(M//B):
        G=rng.random((B,len(E)))<p
        def gates(G): 
            f=[(G[:,F[:,0]]&G[:,F[:,1]]&G[:,F[:,2]]).any(1) for F in FE]
            return np.array([f[2*j]&f[2*j+1] for j in range(J)])
        gN=gates(G)
        for t in range(B):
            K=sorted(rng.choice(n,k,replace=False))
            for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
        gY=gates(G)
        def seq(g):
            out=[]
            for i in range(J+1):   # gates 0..i-1 replaced
                vals=[np.full(B,bool(pat[j])) if j<i else g[j] for j in range(J)]
                out.append(np.any(vals,axis=0))
            return np.array(out)
        mN=seq(gN); mY=seq(gY); c=(mY.astype(int)-mN.astype(int))
        s=(np.diff(c,axis=0)!=0).sum(0); np.add.at(sw,s,1)
        delta+=(c[:-1]-c[1:]).sum(1); tot+=(c[0]-c[-1]).sum()
    delta/=M; tot/=M
    dist={int(i):round(v/M,4) for i,v in enumerate(sw) if v>0}
    print(f"J={J} {name:22s}: switches dist {dist}, E[switches]={sum(i*v for i,v in enumerate(sw))/M:.4f}, sum|Delta|={np.abs(delta).sum():.4f}, total={tot:+.4f}")
