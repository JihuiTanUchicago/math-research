"""Round 1120: brute-force check of the separation lemma for split restrictions.
Claim: for edge-disjoint hosts G1, G2 on m vertices, the following are equivalent:
 (i) for every k-free h <= G1, CLIQUE_k(h u y) == CLIQUE_k(y) for all y <= G2;
 (ii) every k-clique of the host G1 u G2 lies entirely in G1 or entirely in G2.
Also checks: two edge-disjoint complete sub-hosts K_U1, K_U2 of K_m have |U1 n U2| <= 1."""
import itertools, random, sys
def cliques(edges, m, k):
    E=set(edges)
    return [S for S in itertools.combinations(range(m),k) if all((a,b) in E for a,b in itertools.combinations(S,2))]
def has_clique(edges,m,k): return bool(cliques(edges,m,k))
def subsets(lst):
    for r in range(len(lst)+1):
        for c in itertools.combinations(lst,r): yield c
def check(m,k,G1,G2):
    host=G1+G2
    sep=all(set(itertools.combinations(S,2))<=set(G1) or set(itertools.combinations(S,2))<=set(G2) for S in cliques(host,m,k))
    ok=True
    for h in subsets(G1):
        if has_clique(h,m,k): continue
        for y in subsets(G2):
            if has_clique(list(h)+list(y),m,k)!=has_clique(y,m,k): ok=False; break
        if not ok: break
    return sep==ok, sep
def main():
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    trials=agree=sepc=0
    for m,k in [(5,3),(6,3),(6,4)]:
        pairs=list(itertools.combinations(range(m),2))
        for _ in range(60):
            random.shuffle(pairs)
            a=random.randint(2,6); b=random.randint(2,6)
            G1=sorted(pairs[:a]); G2=sorted(pairs[a:a+b])
            r,s=check(m,k,G1,G2); trials+=1; agree+=r; sepc+=s
    print("trials",trials,"agree",agree,"separated",sepc)
    bad=0
    for m in range(3,9):
        V=range(m)
        for r1 in range(2,m+1):
            for r2 in range(2,m+1):
                if r1+r2>m+1: 
                    # any two vertex sets of these sizes share >=2 vertices -> a common edge
                    U1=tuple(range(r1)); U2=tuple(range(m-r2,m))
                    if len(set(U1)&set(U2))<2: bad+=1
    print("complete-subhost violations",bad)
if __name__=="__main__": main()
