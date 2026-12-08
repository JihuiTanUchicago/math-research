# Round 1482: adversarial search for (REC) failures. For a graph, best(q) = min over pivots of max over j of
#   [q^2 P(X_A2 >= j-1) + (1-q^2) P(X_A2 >= j)] - P(X_A >= j)   (positive = (REC) fails for every pivot).
import itertools, sys, io, contextlib, random, time
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
    from r1465_interp import hist
    from r1467_recur import tails
def best_deficit(a,q):
    N=len(a); R=sub_rank(a,list(range(N)))//2
    if R==0: return -1.0
    HA=hist(a); tA=tails(HA,N,q,R); best=9.0
    for u in range(N):
        for v in range(u+1,N):
            if not a[u]>>v&1: continue
            b,_=schur(a,u,v); HB=hist(b) if b else {(0,0):1}; tB=tails(HB,len(b),q,R)+[0.0]
            d=max(q*q*tB[j-1]+(1-q*q)*tB[j]-tA[j] for j in range(1,R+1)); best=min(best,d)
    return best
random.seed(1482); t0=time.time()
for N,iters in [(8,400),(9,240),(10,60)]:
    P=list(itertools.combinations(range(N),2))
    for q in (0.2707,0.5):
        worst=-9; 
        for restart in range(2):
            a=adj_from(N,[e for e in P if random.random()<0.5]); cur=best_deficit(a,q)
            for it in range(iters//2):
                e=random.choice(P); b=list(a); b[e[0]]^=1<<e[1]; b[e[1]]^=1<<e[0]
                if not any(b): continue
                d=best_deficit(b,q)
                if d>=cur: a,cur=b,d
            worst=max(worst,cur)
        print(f"N={N} q={q}: largest min-over-pivots (REC) deficit found = {worst:+.3e} ({'(REC) fails for every pivot' if worst>1e-12 else 'some pivot satisfies (REC)'}), {time.time()-t0:.0f}s")
