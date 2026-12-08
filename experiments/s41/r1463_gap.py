# Round 1463: (a) good pivots for uncertified nonsingular graphs (6 vertices, 3x4 grid, random 3-regular on 12);
# (b) rank ranges covered by R501 and by C1376 for a constant advantage target eps at p = e^(-2), k = n^delta.
import itertools, math, sys, random, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, f, schur
    from r1462_reduce import certified
q=2*math.exp(-2)
def good_pivot(a):
    fa=f(a,q); best=9
    for u in range(len(a)):
        for v in range(u+1,len(a)):
            if a[u]>>v&1:
                b,_=schur(a,u,v); best=min(best,fa/((1-q*q/2)*(f(b,q) if b else 1.0)))
    return best
N=6; pairs=list(itertools.combinations(range(N),2)); cnt=0; worst=0
for code in range(1,1<<len(pairs)):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==N and not certified(a):
        cnt+=1; worst=max(worst,good_pivot(a))
print(f"6 vertices: {cnt} nonsingular uncertified graphs; worst best-pivot ratio {worst:.4f} (<= 1 means a good pivot exists)")
g=adj_from(12,[(4*i+j,4*i+j+1) for i in range(3) for j in range(3)]+[(4*i+j,4*(i+1)+j) for i in range(2) for j in range(4)])
print(f"3x4 grid: best-pivot ratio {good_pivot(g):.4f}")
# (b) rank ranges
p=math.exp(-2); lam=-math.log(1-2*p*p)
for eps in [0.1,0.01]:
    r_hi=math.ceil(math.log(4/eps)/lam)   # C1376 side: 2 (1-2p^2)^(r - t) <= eps/2 with rank loss t <= 2 w.h.p.
    print(f"eps={eps}: C1376 (with rank loss <= 2) covers r >= {r_hi+2}")
    for n,dl in [(10**6,0.3),(10**9,0.3),(10**12,0.3),(10**12,0.45),(10**30,0.45)]:
        k=n**dl; M=2*(k*k/2+30*math.log(n)/(-math.log(1-2*p)))*(k/n)**2
        r_lo=math.floor(math.log2(eps/(math.sqrt(2)*M)))   # R501: 2^(r+1/2) M <= eps
        print(f"   n=1e{round(math.log10(n))} delta={dl}: R501 covers r <= {r_lo};  union covers all r: {r_lo>=r_hi+2}")
