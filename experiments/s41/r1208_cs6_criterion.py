# Round 1208: saturation of cyclotomic VTW hosts. Note: x -> g x maps Cay(S) to Cay(g S), so omitting any single sextic
# class gives isomorphic graphs; non-isomorphic choices arise only for unions of classes. We test, for p = 1 mod 12,
# S = Z_p^* minus T for T = one class {0}, two classes {0,1}, {0,2}, {0,3}: clique number w (k = w + 1) and saturation,
# using symmetry breaking: w = 2 + max over class representatives x in S of w(N(0) cap N(x)) (the sextic group fixes 0
# and is transitive on each class); saturation: w(N(0) cap N(j)) >= k - 2 for j in a class of T (each class of T separately).
# Also records p = A^2 + 3 B^2.
import networkx as nx, time, signal
from sympy import primitive_root
class TO(Exception): pass
def h(s,f): raise TO()
signal.signal(signal.SIGALRM,h)
def rep(p):
    for B in range(1,int(p**0.5)+1):
        A2=p-3*B*B
        if A2>0 and int(A2**0.5)**2==A2: return int(A2**0.5),B
out=[]; t0=time.time()
for p in [61,73,97,109,157]:
    g=primitive_root(p); cls=[set((pow(g,c,p)*pow(g,6*i,p))%p for i in range((p-1)//6)) for c in range(6)]
    for T in ([0],[0,1],[0,2],[0,3]):
        if time.time()-t0>500: break
        S=set(range(1,p))-set().union(*[cls[c] for c in T])
        G=nx.Graph(); G.add_nodes_from(range(p)); G.add_edges_from((x,(x+s)%p) for x in range(p) for s in S)
        N0=set(G[0])
        signal.alarm(int(min(90,max(5,500-(time.time()-t0)))))
        try:
            w=0
            for c in range(6):
                if c in T: continue
                x=min(cls[c]); cn=N0&set(G[x])
                cq,_=nx.max_weight_clique(G.subgraph(cn),weight=None); w=max(w,len(cq)+2)
            k=w+1; sat=[]
            for c in T:
                j=min(cls[c]); cn=N0&set(G[j]); cq,_=nx.max_weight_clique(G.subgraph(cn),weight=None); sat.append(len(cq)>=k-2)
            signal.alarm(0)
            A,B=rep(p)
            out.append(f"p={p} (A,B)=({A},{B}) omit classes {T}: w={w}, k={k}, saturated per omitted class {sat}")
        except TO:
            out.append(f"p={p} omit {T}: timeout")
        print(out[-1],flush=True)
open('experiments/s41/r1208_out.txt','w').write("\n".join(out)+"\n")
