# Round 1214: orbital constants of clique patterns K_r (r = 3..7) on selected VTW hosts. For K_r, C_{K_r}(H) =
# (#K_(r-2) in the common neighbourhood of a non-edge) / (average over edge classes of #K_(r-2) in the common
# neighbourhood of an edge) (homomorphisms of cliques are injective). Counting by bitset recursion.
import time
from sympy import primitive_root
def host(p,d):
    g=primitive_root(p); cls=[sorted(set((pow(g,c,p)*pow(g,d*i,p))%p for i in range((p-1)//d))) for c in range(d)]
    S=set(range(1,p))-set(cls[0]); adj=[0]*p
    for x in range(p):
        for s in S: adj[x]|=1<<((x+s)%p)
    return adj,[cls[c][0] for c in range(1,d)],cls[0][0]
def count_cliques(adj,P,s):
    if s==0: return 1
    tot=0; Q=P
    while Q:
        v=(Q&-Q).bit_length()-1; Q&=Q-1
        if s==1: tot+=1
        else: tot+=count_cliques(adj,Q&adj[v],s-1)
    return tot
out=[]; t0=time.time()
for p,d in [(61,6),(89,4),(97,6)]:
    adj,erep,nrep=host(p,d); row=[]
    for r in range(3,8):
        if time.time()-t0>500: break
        s=r-2
        cn=count_cliques(adj,adj[0]&adj[nrep],s)
        ce=[count_cliques(adj,adj[0]&adj[x],s) for x in erep]
        row.append(f"K_{r}: {cn/(sum(ce)/len(ce)):.4f} (max edge class ratio {cn/max(ce):.4f})")
    out.append(f"p={p} d={d}: orbital constant C_(K_r)(H): "+"; ".join(row)); print(out[-1],flush=True)
open('experiments/s41/r1214_out.txt','w').write("\n".join(out)+"\n")
