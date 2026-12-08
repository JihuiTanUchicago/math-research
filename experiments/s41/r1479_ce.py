# Round 1479: for the 9-vertex graphs where the min-degree rule fails Hall, test all pivots for Hall and for (REC) (R510), and C1382 itself.
import itertools, sys, io, contextlib, random, math
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import pivots
    from r1473_hall import full_matching
    from r1467_recur import pivot_ok
    from r1465_interp import hist
    from r1466_dom import dom_gap
random.seed(14799); N=9; P=list(itertools.combinations(range(N),2))
for g in range(200):
    a=adj_from(N,[e for e in P if random.random()<random.choice([0.25,0.4,0.55,0.7])])
    if sub_rank(a,list(range(N)))==0: continue
    if any(full_matching(a,u,v)[0] for (u,v) in pivots(a)): continue
    E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    hall=[e for e in E if full_matching(a,*e)[0]]; HA=hist(a); rec=[e for e in E if pivot_ok(a,e[0],e[1],HA)]
    print(f"graph {g}: masks {a}; rank {sub_rank(a,list(range(N)))}; edges {len(E)}; pivots satisfying Hall {len(hall)}; pivots satisfying (REC) {len(rec)}; C1382 tail gap {dom_gap(a):+.2e}")
