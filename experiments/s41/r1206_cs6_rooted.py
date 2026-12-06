# Round 1206: rooted clique statistics of the CS6 hosts H_p = Cay(Z_p, Z_p^* minus one sextic class), p = 61, 97 (and
# 109, 157 if p = 1 mod 12 and time allows). For the representative non-edge (0, j) and the edge representatives (0, i)
# (one per included class; the sextic group acts as automorphisms fixing 0), count K_r inside the common neighbourhood
# for r = 1 (codegree), 2 (edges), 3 (triangles), 4 (K_4). Margin_r = max over edges - value on the non-edge.
import numpy as np, itertools
from sympy import primitive_root
def counts(A,C):
    B=A[np.ix_(C,C)].astype(np.int64); n=len(C)
    e=int(B.sum()//2); B2=B@B; tri=int(np.trace(B2@B)//6)
    k4=0
    for a in range(n):
        Na=np.nonzero(B[a])[0]; Na=Na[Na>a]
        if len(Na)<3: continue
        S=B[np.ix_(Na,Na)]
        k4+=int(np.trace(S@S@S)//6)
    return [n,e,tri,k4]
out=[]
for p in (61,97,109,157):
    g=primitive_root(p); H=[pow(g,6*i,p) for i in range((p-1)//6)]
    cos=[sorted((pow(g,c,p)*h)%p for h in H) for c in range(6)]
    omit=0; S=set(x for c in range(1,6) for x in cos[c])
    A=np.zeros((p,p),bool)
    for x in range(p):
        for s in S: A[x,(x+s)%p]=True
    N0=np.nonzero(A[0])[0]
    def cn(j): return np.array([x for x in N0 if A[j,x]])
    non=cos[omit][0]; vn=counts(A,cn(non))
    ve=[counts(A,cn(cos[c][0])) for c in range(1,6)]
    mx=[max(v[r] for v in ve) for r in range(4)]
    marg=[mx[r]-vn[r] for r in range(4)]
    out.append(f"p={p}: non-edge (codeg, edges, triangles, K4 in common nbhd) = {vn}; max over edge classes = {mx}; margins = {marg}")
    print(out[-1],flush=True)
open('experiments/s41/r1206_out.txt','w').write("\n".join(out)+"\n")
