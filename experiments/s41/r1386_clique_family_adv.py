# Heavy overlap: F = all l-subsets of a u-set U (the CLQF family). A = 'G[U] contains K_l'. Dominated law Y = N + E(K).
# n = 60, k = 6, threshold density p; l = 3 (trace test) and l = 4 (common-neighbourhood test). Monte Carlo of the true adv,
# exact mu, Janson Delta (ordered pairs sharing >= 2 vertices), JH bound (R428), g(l) sqrt(Delta), g(l)/e.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1386)
n=60; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1])
def g(x): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
def has_clique(A,l):
    if l==3: return np.einsum('bij,bjk,bki->b',A,A,A)>0
    if l==4:
        out=np.zeros(A.shape[0],bool); u=A.shape[1]
        for i in range(u):
            for j in range(i+1,u):
                cn=A[:,i,:]*A[:,j,:]*A[:,i,j][:,None]           # common neighbours of an edge ij
                out|=np.einsum('bk,bkl,bl->b',cn,A,cn)>0
        return out
print(f"n={n} k={k} p={p:.4f}; g(3)={g(3):.4f} g(4)={g(4):.4f}")
for l,us in ((3,(6,10,15,20,30)),(4,(8,12,16))):
    for u in us:
        mu=math.comb(u,l)*p**math.comb(l,2)
        Delta=mu*sum(math.comb(l,s)*math.comb(u-l,l-s)*p**(math.comb(l,2)-math.comb(s,2)) for s in range(2,l))
        jan=min(1.0,math.exp(-mu+Delta/2), math.exp(-mu*mu/(2*Delta)) if Delta>=mu else 1.0)
        jh=g(l)*mu*jan
        hits={"X":0,"Y":0}; B=4000 if l==3 else 1000
        for law in "XY":
            for _ in range(M//B):
                A=(rng.random((B,u,u))<p); A=np.triu(A,1); A=(A|A.transpose(0,2,1)).astype(np.float32)
                if law=="Y":
                    # K uniform k-set of [n]; U = first u vertices; plant the part of K inside U
                    for t in range(B):
                        K=rng.choice(n,k,replace=False); KU=K[K<u]
                        if len(KU)>=2:
                            A[t][np.ix_(KU,KU)]=1; A[t][KU,KU]=0
                hits[law]+=int(has_clique(A,l).sum())
        adv=(hits["Y"]-hits["X"])/M; PX=hits["X"]/M
        print(f"  l={l} u={u:2d}: mu={mu:7.3f} Delta={Delta:8.3f} P_X[A]={PX:.3f} adv={adv:+.4f} (se~{math.sqrt(0.5/M):.4f})  JH={jh:.4f}  g sqrt(Delta/e)={g(l)*math.sqrt(Delta/math.e):.4f}  g/e={g(l)/math.e:.4f}")
