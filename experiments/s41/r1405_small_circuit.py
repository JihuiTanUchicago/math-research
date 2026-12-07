# Round 1405 (item 83): a small non-trivial monotone circuit for k-clique at threshold density, its
# Razborov-type approximation (AND: unions of size <= l kept, larger discarded; OR: union of terms),
# and the two-sided switching of the per-gate error events D_g by a planted k-clique.
# Circuit: top OR over a random family F of S_top k-sets; gate(W) for |W| >= 3 is the AND of the three
# gates gate(W - w_i), i = 0,1,2 (W sorted); gate of a pair is the edge variable. Gates are shared.
# Error of AND gate g: D_g = AND of the inputs' approximators AND NOT approx(g).
# For each (X, K): gates whose D_g switches (0 -> 1 or 1 -> 0) when K is planted; for each switch the
# size a of a minimal switching subset of K found by greedy shrinking (planting a clique on A subset K).
import random, itertools, sys
from math import comb
def build(F):
    gates={}  # frozenset W -> list of child W's
    def g(W):
        if W in gates: return
        if len(W)==2: gates[W]=None; return
        s=sorted(W); ch=[W-{s[i]} for i in range(3)]
        gates[W]=ch
        for c in ch: g(c)
    for V in F: g(frozenset(V))
    order=sorted(gates,key=len)
    return gates,order
def approx_terms(gates,order,l):
    T={}
    for W in order:
        if gates[W] is None: T[W]={W}; continue
        cur={frozenset()}
        for c in gates[W]:
            cur={A|B for A in cur for B in T[c] if len(A|B)<=l}
        # minimalize
        cur=sorted(cur,key=len); m=[]
        for A in cur:
            if not any(B<=A for B in m): m.append(A)
        T[W]=set(m)
    return T
def isclq(A,adj):
    s=list(A)
    return all(adj[s[i]]>>s[j]&1 for i in range(len(s)) for j in range(i+1,len(s)))
def errors(gates,order,T,adj):
    av={}
    for W in order: av[W]=any(isclq(A,adj) for A in T[W])
    D={}
    for W in order:
        if gates[W] is None: continue
        D[W]= all(av[c] for c in gates[W]) and not av[W]
    return D,av
def plant(adj,A):
    Y=adj[:]
    for u in A:
        for v in A:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,S_top,samples,seed=3):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    F=set()
    while len(F)<S_top: F.add(tuple(sorted(rnd.sample(range(n),k))))
    gates,order=build(F); T=approx_terms(gates,order,l)
    tops=[frozenset(V) for V in F]
    byA={}; nsw=0; outsw=0; apx_out=0; S=len(gates)
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        DX,_=errors(gates,order,T,adj); DY,avY=errors(gates,order,T,Y)
        outX=any(isclq(V,adj) for V in tops); outY=any(isclq(V,Y) for V in tops)
        outsw+= (outY and not outX); apx_out+=any(avY[V] for V in tops)
        for W in DX:
            if DX[W]!=DY[W]:
                nsw+=1
                A=list(K)
                for v in list(K):
                    B=[x for x in A if x!=v]
                    if len(B)>=2:
                        DB,_=errors({W2:gates[W2] for W2 in gates},order,T,plant(adj,B)) if False else (None,None)
                # cheap greedy: recompute only gate W's error on plant(adj,B)
                def DW(Yb):
                    av=lambda Z: any(isclq(Aa,Yb) for Aa in T[Z])
                    return all(av(c) for c in gates[W]) and not av(W)
                for v in list(K):
                    B=[x for x in A if x!=v]
                    if len(B)>=2 and DW(plant(adj,B))!=DX[W]: A=B
                a=len(A); byA[a]=byA.get(a,0)+1
    return p,S,len(F),outsw/samples,apx_out/samples,nsw/samples,{a:c/samples for a,c in sorted(byA.items())}
if __name__=="__main__":
    for n,k,l,St,sm in [(16,5,3,16,300),(16,5,4,16,300),(24,5,3,24,200),(24,5,4,24,200),(32,5,4,32,150),
                        (24,5,4,144,100),(16,6,4,16,200),(24,6,4,24,150),(32,6,4,32,100),(24,6,4,144,60)]:
        p,S,Ft,o,ao,ns,b=run(n,k,l,St,sm)
        small=sum(c for a,c in b.items() if a<=l); big=sum(c for a,c in b.items() if a>l)
        print(f"n={n} k={k} l={l} |F|={Ft} S={S} p={p:.3f} P[out 0->1]={o:.3f} P[apx out on Y]={ao:.3f} E#switches={ns:.2f} a<=l:{small:.3f} a>l:{big:.3f} byA={ {a:round(c,3) for a,c in b.items()} }")
        sys.stdout.flush()
