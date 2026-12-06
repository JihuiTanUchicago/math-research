# Round 1151: search for count-neutral gadget pairs (H, H') on s vertices:
# same vertex-by-vertex degree vector, same edge count, same triangle count,
# but clique number omega(H) = k > omega(H').  (Equal induced 3-vertex census
# follows: edges, triangles and sum C(deg,2) fix all four 3-vertex types.)
# H is built as K_k on Q plus random extra structure; H' = H after a sequence
# of degree-preserving switches touching Q.  Exact checks by brute force.
import itertools, random, sys
random.seed(1151)
def tri(E, s):
    adj=[set() for _ in range(s)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    return sum(len(adj[a]&adj[b]) for a,b in E)//3, adj
def omega(adj, s):
    best=0
    def ext(R, P):
        nonlocal best
        if not P: best=max(best,len(R)); return
        for v in list(P):
            if len(R)+len(P)<=best: return
            ext(R+[v], P & adj[v]); P = P - {v}
    ext([], set(range(s))); return best
def census3(adj, s):
    c=[0,0,0,0]
    for a,b,d in itertools.combinations(range(s),3):
        c[(b in adj[a])+(d in adj[a])+(d in adj[b])]+=1
    return c
def census4(adj, s):
    from collections import Counter
    C=Counter()
    for q in itertools.combinations(range(s),4):
        e=tuple(sorted(sum(1 for y in q if y in adj[x]) for x in q)); C[e]+=1
    return C
out=[]
for k,s,extra in [(4,9,6),(5,11,8),(6,13,10),(7,15,12)]:
    found=0; tries=0
    while found<3 and tries<200000:
        tries+=1
        Q=list(range(k)); E=set(frozenset(p) for p in itertools.combinations(Q,2))
        others=list(range(k,s))
        while len(E)<k*(k-1)//2+extra:
            a,b=random.sample(range(s),2)
            if a in Q and b in Q: continue
            E.add(frozenset((a,b)))
        El=[tuple(e) for e in E]; t0,adj0=tri(El,s)
        if omega(adj0,s)!=k: continue
        # one switch: remove ab (in Q) and cd (elsewhere), add ac, bd (or ad, bc)
        a,b=random.sample(Q,2); cand=[e for e in El if not (set(e)&{a,b})]
        if not cand: continue
        c,d=random.choice(cand)
        if random.random()<0.5: c,d=d,c
        new={frozenset((a,c)),frozenset((b,d))}
        if new & E: continue
        E2=(E-{frozenset((a,b)),frozenset((c,d))})|new
        E2l=[tuple(e) for e in E2]; t1,adj1=tri(E2l,s)
        if t1!=t0: continue
        w=omega(adj1,s)
        if w>=k: continue
        c30,c31=census3(adj0,s),census3(adj1,s)
        d0=[len(adj0[v]) for v in range(s)]; d1=[len(adj1[v]) for v in range(s)]
        c40,c41=census4(adj0,s),census4(adj1,s)
        diff4=sum(abs(c40[x]-c41[x]) for x in set(c40)|set(c41))
        found+=1
        out.append(f"k={k} s={s} |E|={len(E)} tri={t0}->{t1} omega={k}->{w} degvec_equal={d0==d1} census3 {c30} vs {c31} equal={c30==c31} census4_L1diff={diff4} |Delta|=4 tries={tries}")
    out.append(f"k={k} s={s}: found {found} in {tries} tries")
open('r1151_out.txt','w').write("\n".join(out)+"\n"); print("\n".join(out))
