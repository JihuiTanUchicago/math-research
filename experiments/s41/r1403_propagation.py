# Round 1403: propagation-weighted switching mass in the exact shared-subclique circuit
# (k-set gate = AND of its triangle gates; K4 gates = AND of triangles; output = OR of k-set gates).
# X ~ G(n,p) conditioned on output 0; K uniform k-set; Y = X + clique on K.
# A gate g (triangle or K4 on V, V subset K) switched by the planting is output-pivotal (two-sided form:
# forcing g back to its X value turns the output of Y back to 0) iff every k-clique of Y contains V.
# Propagation-weighted mass at size a = E_K[number of distinct switching sets M(V) of size a, V subset K,
# with at least one pivotal gate] ; unweighted = same without the pivotal condition.
import random, itertools, sys
from math import comb
def kcliques(adj,n,k):
    out=[]
    def ext(cl,cand):
        if len(cl)==k: out.append(cl); return
        while cand:
            v=(cand&-cand).bit_length()-1; cand&=cand-1
            ext(cl+[v],cand&adj[v])
    ext([],(1<<n)-1)
    return out
def run(n,k,trials,seed=7):
    p=comb(n,k)**(-1/comb(k,2)); rnd=random.Random(seed)
    tot={}; done=0
    while done<trials:
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        if kcliques(adj,n,k): continue
        K=rnd.sample(range(n),k); Y=adj[:]
        for u in K:
            for v in K:
                if u!=v: Y[u]|=1<<v
        cls=[sum(1<<x for x in c) for c in kcliques(Y,n,k)]
        common=(1<<n)-1
        for c in cls: common&=c
        for s in (3,4):
            seenU={}; seenP={}
            for V in itertools.combinations(sorted(K),s):
                M=0
                for i in range(s):
                    for j in range(i+1,s):
                        if not (adj[V[i]]>>V[j])&1: M|=(1<<V[i])|(1<<V[j])
                if M==0: continue
                a=bin(M).count('1'); Vm=sum(1<<x for x in V)
                seenU.setdefault(a,set()).add(M)
                if Vm&common==Vm: seenP.setdefault(a,set()).add(M)
            for a in seenU:
                d=tot.setdefault((s,a),[0,0]); d[0]+=len(seenU[a]); d[1]+=len(seenP.get(a,()))
        tot.setdefault('ncl',[0,0]); tot['ncl'][0]+=len(cls); tot['ncl'][1]+=1
        done+=1
    return p,tot
for n,k,tr in [(16,5,300),(20,5,300),(24,5,200),(16,6,300),(20,6,200),(24,6,100)]:
    p,tot=run(n,k,tr)
    print(f"n={n} k={k} p={p:.3f} mean #k-cliques in Y={tot['ncl'][0]/tot['ncl'][1]:.3f}")
    for key in sorted(x for x in tot if x!='ncl'):
        U,P=tot[key]; print(f"  s={key[0]} a={key[1]}  unweighted={U/tr:.3f}  pivotal-weighted={P/tr:.3f}  ratio={P/max(U,1):.3f}")
    sys.stdout.flush()
