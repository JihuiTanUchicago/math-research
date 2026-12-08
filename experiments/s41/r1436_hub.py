# Round 1436: hub detector C = OR over (k-1)-sets W of AND(clique-structure on W, OR over v not in W of AND_w edge(v,w)).
# Exact small-error probabilities of its two kinds of first discarded unions on T(K) (K = W* + v*):
# (a) W-branch (triangle leaves, worst case from R474): 3p^2 + O(L2 p^(L2-3));
# (b) star branch (edge leaves): terms are cliques on prefix {v*, w_1..w_(L2-1)} and the edge {v*, w_L2}; the new
#     vertex w_L2 has degree 1 in H, so P[small] = 1 - P[all vertices covered], computed exactly by inclusion-exclusion.
import itertools
def p_small(T1,T2,p):
    W=sorted(set(T1)|set(T2))
    H={e for e in itertools.combinations(sorted(T1),2)}|{e for e in itertools.combinations(sorted(T2),2)}
    tot=0.0
    for r in range(len(W)+1):
        for S in itertools.combinations(W,r):
            S=set(S); e=sum(1 for (a,b) in H if a in S or b in S)
            tot+=(-1)**r*p**e
    return 1-tot-p**len(H)
print("L2 p | star-branch P[small] | triangle-branch worst 3p^2 | share of hub tree >= 1 - min")
for L2 in (3,4,6,8,10):
    for p in (0.43,0.34,0.24,0.14):
        star=p_small(tuple(range(L2)),(0,L2),p)
        tri=3*p*p
        print(L2,p,round(star,4),round(tri,4),round(1-min(star,tri),4))
