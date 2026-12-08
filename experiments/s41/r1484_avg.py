# Round 1484: pivot-averaged recursion. Since mixtures preserve the induction (each Schur complement dominates Bin(r-1,q^2)),
# it suffices that for all j: average over pivots (uniform over edges) of [q^2 P(X_A2 >= j-1) + (1-q^2) P(X_A2 >= j)] <= P(X_A >= j).
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
    from r1465_interp import hist
    from r1467_recur import tails
qs=[0.1,0.2707,0.5,0.8]
def avg_deficit(a):
    N=len(a); R=sub_rank(a,list(range(N)))//2
    if R==0: return -1
    E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]; HA=hist(a); worst=-9
    Bs=[schur(a,*e)[0] for e in E]; HBs=[(hist(b) if b else {(0,0):1}, len(b)) for b in Bs]
    for q in qs:
        tA=tails(HA,N,q,R)
        tBs=[tails(H,n,q,R)+[0.0] for H,n in HBs]
        for j in range(1,R+1):
            rhs=sum(q*q*t[j-1]+(1-q*q)*t[j] for t in tBs)/len(E); worst=max(worst,rhs-tA[j])
    return worst
def survey(graphs,label):
    tot=0; viol=0; worst=-9
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        tot+=1; d=avg_deficit(a); worst=max(worst,d); viol+=d>1e-12
    print(f"{label}: {tot} graphs; uniform-pivot-average recursion violated in {viol}; largest averaged deficit {worst:+.3e}")
N=6; pairs=list(itertools.combinations(range(N),2))
survey((adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs))),"6 vertices (all)")
random.seed(1484)
for N,c in [(7,800),(8,250),(9,60)]:
    P=list(itertools.combinations(range(N),2))
    survey((adj_from(N,[e for e in P if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(c)),f"{N} vertices ({c} random)")
survey([[396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140],[498,337,464,448,455,385,159,381,191]],"F245/F246 graphs")
