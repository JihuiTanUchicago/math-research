# Round 1485: double counting for C1392. With r(.) = rank of the principal submatrix, for an edge uv and U containing u, v
# (S0 = U - {u,v}), the per-edge contribution to P(X_A >= j) - RHS(uv) with weight q^(|U|-2) (1-q)^(N-|U|) is
#   delta(uv,U) = q(1-q) ([r(U-v) >= 2j] + [r(U-u) >= 2j] - 2[r(U) - 2 >= 2j]) + (1-q)^2 ([r(U-u-v) >= 2j] - [r(U) - 2 >= 2j]).
# C1392 is sum over U of weight(U) sum over edges uv inside U of delta(uv,U) >= 0. Test the per-U statement (for each U, j, q)
# and the per-|U| aggregate, on all graphs with <= 6 vertices.
import itertools, sys, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
qs=[0.1,0.2707,0.5,0.8]
def check(a):
    N=len(a); r={}
    for m in range(1<<N): r[m]=sub_rank(a,[i for i in range(N) if m>>i&1])
    R=r[(1<<N)-1]//2; perU_fail=0; perSize_fail=0; total_fail=0; worstU=None
    for q in qs:
        for j in range(1,R+1):
            size_sum={}; tot=0.0
            for U in range(1<<N):
                Ul=[i for i in range(N) if U>>i&1]; s=0.0
                for u,v in itertools.combinations(Ul,2):
                    if not a[u]>>v&1: continue
                    rU=r[U]; base=1.0 if rU-2>=2*j else 0.0
                    s+=q*(1-q)*((r[U&~(1<<v)]>=2*j)+(r[U&~(1<<u)]>=2*j)-2*base)+(1-q)**2*((r[U&~(1<<u)&~(1<<v)]>=2*j)-base)
                wgt=q**(len(Ul)-2)*(1-q)**(N-len(Ul)) if len(Ul)>=2 else 0
                if s< -1e-12:
                    perU_fail+=1
                    if worstU is None: worstU=(Ul,j,q,s)
                size_sum[len(Ul)]=size_sum.get(len(Ul),0)+wgt*s; tot+=wgt*s
            perSize_fail+=sum(1 for v in size_sum.values() if v< -1e-12); total_fail+= tot< -1e-12
    return perU_fail,perSize_fail,total_fail,worstU
N=6; pairs=list(itertools.combinations(range(N),2)); g=0; pu=0; ps=0; tf=0; ex=None; gu=0
for code in range(1,1<<len(pairs),5):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==0: continue
    g+=1; x,y,z,w=check(a); pu+=x; ps+=y; tf+=z; gu+= x>0
    if w and ex is None: ex=(a,w)
print(f"6 vertices (every 5th labelled graph): {g} graphs; graphs with some per-U violation {gu} (total per-(U,j,q) violations {pu}); per-|U| aggregate violations {ps}; total (C1392) violations {tf}")
if ex: print("   first per-U violation: graph masks",ex[0],"U, j, q, value",ex[1])
