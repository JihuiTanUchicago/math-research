# Round 1405 part 2: plant K drawn from the circuit's own family F (so the output switches 0 -> 1 whenever
# X has no F-clique); the approximated output stays 0 (k > l), so some error on the chain of K must switch.
# For each sample: minimal switching size a of each switching error gate W subset K (greedy shrink),
# and the smallest a among them ("responsible size"). Reports the distribution of the responsible size.
import random, sys
sys.path.insert(0,'experiments/s41')
from r1405_small_circuit import build, approx_terms, isclq, errors, plant
from math import comb
def run(n,k,l,S_top,samples,seed=5):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    F=set()
    while len(F)<S_top: F.add(tuple(sorted(rnd.sample(range(n),k))))
    F=list(F); gates,order=build(F); T=approx_terms(gates,order,l)
    resp={}; allsw={}; done=0
    while done<samples:
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        if any(isclq(V,adj) for V in F): continue
        K=list(rnd.choice(F)); Y=plant(adj,K); Ks=frozenset(K)
        DX,_=errors(gates,order,T,adj); DY,_=errors(gates,order,T,Y)
        best=None
        for W in DX:
            if W<=Ks and DX[W]!=DY[W]:
                def DW(Yb):
                    av=lambda Z: any(isclq(A,Yb) for A in T[Z])
                    return all(av(c) for c in gates[W]) and not av(W)
                A=list(K)
                for v in list(K):
                    B=[x for x in A if x!=v]
                    if len(B)>=2 and DW(plant(adj,B))!=DX[W]: A=B
                a=len(A); allsw[a]=allsw.get(a,0)+1
                best=a if best is None else min(best,a)
        resp[best]=resp.get(best,0)+1; done+=1
    return p,len(gates),{a:c/samples for a,c in sorted(resp.items(),key=lambda x:(x[0] is None,x[0] or 0))},{a:round(c/samples,2) for a,c in sorted(allsw.items())}
for n,k,l,St,sm in [(16,5,3,16,200),(24,5,3,24,200),(32,5,3,32,150),(16,5,4,16,200),(24,5,4,24,200),(32,5,4,32,150),(16,6,4,16,150),(24,6,4,24,120),(32,6,4,32,80)]:
    p,S,r,al=run(n,k,l,St,sm)
    print(f"n={n} k={k} l={l} S={S} p={p:.3f} responsible-size dist={ {a:round(c,3) for a,c in r.items()} } switches per sample by a={al}")
    sys.stdout.flush()
