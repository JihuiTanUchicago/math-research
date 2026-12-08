# Round 1466: stochastic domination rank(A_S)/2 >=_st Bin(r, q^2) (the matching of the same rank), exact on all graphs with <= 6 vertices
# and on examples up to 12 vertices, on a q-grid; plus the pointwise matching certificate (a perfect matching mu of a nonsingular W such that
# every union of mu-pairs induces a nonsingular submatrix), which would prove domination.
import itertools, math, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1465_interp import hist
grid=[0.05*i for i in range(1,20)]
def dom_gap(a):
    N=len(a); r=sub_rank(a,list(range(N)))//2; H=hist(a); worst=1.0
    for q in grid:
        P=[0.0]*(r+1)
        for (s,rk),c in H.items(): P[rk//2]+=c*q**s*(1-q)**(N-s)
        tailA=[sum(P[j:]) for j in range(r+1)]
        b=[math.comb(r,j)*q**(2*j)*(1-q*q)**(r-j) for j in range(r+1)]; tailM=[sum(b[j:]) for j in range(r+1)]
        for j in range(r+1): worst=min(worst,tailA[j]-tailM[j])
    return worst
def good_matching(a):
    N=len(a); r=sub_rank(a,list(range(N)))//2
    for W in itertools.combinations(range(N),2*r):
        if sub_rank(a,list(W))!=2*r: continue
        # enumerate perfect matchings of W using edges of a
        def pm(rest):
            if not rest: yield []; return
            u=rest[0]
            for v in rest[1:]:
                if a[u]>>v&1:
                    for m in pm([x for x in rest if x not in (u,v)]): yield [(u,v)]+m
        for mu in pm(list(W)):
            if all(sub_rank(a,[x for pr in sub for x in pr])==2*len(sub) for t in range(2,r+1) for sub in itertools.combinations(mu,t)):
                return True
    return False
N=6; pairs=list(itertools.combinations(range(N),2)); tot=0; viol=0; gm=0; worst=1
for code in range(1,1<<len(pairs)):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==0: continue
    tot+=1; d=dom_gap(a); worst=min(worst,d); viol+=d<-1e-12; gm+=good_matching(a)
print(f"6 vertices: {tot} graphs; domination violations: {viol} (min tail gap {worst:.2e}); graphs with a good matching certificate: {gm}")
def show(name,N,E):
    a=adj_from(N,E); print(f"{name:16s} min tail gap {dom_gap(a):+.4f}; good matching certificate: {good_matching(a)}")
for n in [5,6,9,12]: show(f"cycle C{n}",n,[(i,(i+1)%n) for i in range(n)])
show("grid 3x4",12,[(4*i+j,4*i+j+1) for i in range(3) for j in range(3)]+[(4*i+j,4*(i+1)+j) for i in range(2) for j in range(4)])
random.seed(1466)
for t in range(2):
    E=[e for e in itertools.combinations(range(10),2) if random.random()<0.4]; show(f"G(10,0.4) #{t}",10,E)
