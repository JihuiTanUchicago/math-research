# Round 1406: the CAP setting. Gate g = AND(f1, f2), f_i = OR of the l-clique indicators over all l-subsets
# of U_i (|U_i| = m chosen so that P[f_i on] is about 1/2 at threshold density); |U1 cap U2| < l, so the
# approximator of g (unions of size <= l) is empty and the error is D_g = f1 AND f2.
# K: k-set containing an l-subset T1 of U1 and T2 of U2 (|T1 cap T2| = t), as when g lies on K's path.
# Measure, given that D_g switches 0 -> 1, the minimal switching size a (greedy shrink inside K).
import random, itertools, sys
from math import comb
def isclq(A,adj):
    s=list(A); return all(adj[s[i]]>>s[j]&1 for i in range(len(s)) for j in range(i+1,len(s)))
def f(U,l,adj): return any(isclq(T,adj) for T in itertools.combinations(U,l))
def plant(adj,A):
    Y=adj[:]
    for u in A:
        for v in A:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,t,samples,seed=11):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<0.69 and m+1<=(n-k)//2+l: m+=1
    hist={}; on1=0; sw=0; tries=0
    while sw<samples and tries<200*samples:
        tries+=1
        verts=list(range(n)); rnd.shuffle(verts)
        T1=verts[:l]; T2=verts[l-t:2*l-t]          # |T1 cap T2| = t
        rest=verts[2*l-t:]
        K=T1+[v for v in T2 if v not in T1]; K+=rest[:k-len(K)]; rest=rest[k-len(K)+ (0):]
        rest=[v for v in verts if v not in K]
        U1=T1+rest[:m-l]; U2=T2+rest[m-l:2*(m-l)]   # U1 cap U2 = T1 cap T2, size t < l
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        D=lambda G: f(U1,l,G) and f(U2,l,G)
        if D(adj): continue
        Y=plant(adj,K)
        if not D(Y): continue
        sw+=1; on1+= (f(U1,l,adj) or f(U2,l,adj))
        A=list(K)
        for v in list(K):
            B=[x for x in A if x!=v]
            if len(B)>=2 and D(plant(adj,B)): A=B
        hist[len(A)]=hist.get(len(A),0)+1
    return p,m,on1/sw,{a:round(c/sw,3) for a,c in sorted(hist.items())}
for n,k,l,t,sm in [(16,5,3,1,300),(24,5,3,1,300),(32,5,3,1,300),(40,5,3,1,300),
                   (16,6,3,0,300),(24,6,3,0,300),(32,6,3,0,300),(40,6,3,0,300),
                   (16,6,4,2,200),(24,6,4,2,200),(32,6,4,2,200),(40,6,4,2,200)]:
    p,m,o,h=run(n,k,l,t,sm)
    sm_=sum(c for a,c in h.items() if a<=l)
    print(f"n={n} k={k} l={l} t={t} p={p:.3f} m={m} P[one input already on | switch]={o:.3f} P[a<=l]={sm_:.3f} hist={h}")
    sys.stdout.flush()
