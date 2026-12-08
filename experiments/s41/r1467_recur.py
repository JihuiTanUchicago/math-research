# Round 1467: pivot recursion for C1382: for a pivot (u,v) with Schur complement A2 on the rest, test
#   P[rank(A_S) >= 2j] >= q^2 P[rank(A2_S') >= 2j-2] + (1-q^2) P[rank(A2_S') >= 2j]   for all j and q on a grid,
# which with induction (domination for A2) gives domination for A. Exhaustive on 6 vertices, plus 3x4 grid and G(10,0.4) examples.
import itertools, math, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
    from r1465_interp import hist
grid=[0.05*i for i in range(1,20)]
def tails(H,N,q,R):
    P=[0.0]*(R+2)
    for (s,rk),c in H.items(): P[rk//2]+=c*q**s*(1-q)**(N-s)
    return [sum(P[j:]) for j in range(R+2)]
def pivot_ok(a,u,v,HA):
    N=len(a); R=sub_rank(a,list(range(N)))//2
    b,_=schur(a,u,v); HB=hist(b) if b else {(0,0):1}; NB=len(b)
    for q in grid:
        tA=tails(HA,N,q,R); tB=tails(HB,NB,q,R)+[0.0]
        for j in range(1,R+1):
            if tA[j] < q*q*tB[j-1]+(1-q*q)*tB[j]-1e-12: return False
    return True
def best(a):
    HA=hist(a); E=[(u,v) for u in range(len(a)) for v in range(u+1,len(a)) if a[u]>>v&1]
    oks=[pivot_ok(a,u,v,HA) for u,v in E]; return any(oks), sum(oks), len(E)
N=6; pairs=list(itertools.combinations(range(N),2)); tot=0; nogood=0; fixedfail=0; pivots=0
for code in range(1,1<<len(pairs)):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==0: continue
    tot+=1; ok,cnt,ne=best(a); nogood+=not ok; fixedfail+=ne-cnt; pivots+=ne
print(f"6 vertices: {tot} graphs; graphs with no pivot satisfying the recursion: {nogood}; failing (graph,pivot) pairs {fixedfail}/{pivots}")
g=adj_from(12,[(4*i+j,4*i+j+1) for i in range(3) for j in range(3)]+[(4*i+j,4*(i+1)+j) for i in range(2) for j in range(4)])
ok,cnt,ne=best(g); print(f"3x4 grid: good pivots for the recursion {cnt}/{ne}")
random.seed(1466)
for t in range(2):
    E=[e for e in itertools.combinations(range(10),2) if random.random()<0.4]; a=adj_from(10,E); ok,cnt,ne=best(a)
    print(f"G(10,0.4) #{t}: good pivots for the recursion {cnt}/{ne}")
