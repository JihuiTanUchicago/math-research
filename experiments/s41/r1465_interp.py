# Round 1465: g(q) = log f(A) / (r log(1 - q^2/2)) on a q-grid (C1377 <=> g >= 1), monotonicity of g in q,
# and structural pivot rules (min |N(u) xor N(v)|; min-degree vertex with min-degree neighbour) on all graphs with <= 6 vertices.
import itertools, math, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
def hist(a):
    N=len(a); H={}
    for mask in range(1<<N):
        S=[i for i in range(N) if mask>>i&1]; key=(len(S),sub_rank(a,S)); H[key]=H.get(key,0)+1
    return H
def fH(H,N,q): return sum(c*q**s*(1-q)**(N-s)*2.0**(-r/2) for (s,r),c in H.items())
grid=[0.05*i for i in range(1,21)]
def g_curve(a):
    N=len(a); r=sub_rank(a,list(range(N)))/2; H=hist(a)
    return [math.log(fH(H,N,q))/(r*math.log(1-q*q/2)) if q<1 else (math.log(fH(H,N,q))/(r*math.log(0.5))) for q in grid]
ming=9; nonmono=0; tot=0
N=6; pairs=list(itertools.combinations(range(N),2))
rule_fail={"symdiff":0,"mindeg":0}; q0=2*math.exp(-2)
for code in range(1,1<<len(pairs)):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==0: continue
    tot+=1; g=g_curve(a); ming=min(ming,min(g))
    if any(g[i+1]<g[i]-1e-9 for i in range(len(g)-1)): nonmono+=1
    H=hist(a); fa=fH(H,N,q0)
    def ok(u,v):
        b,_=schur(a,u,v); fb=fH(hist(b),len(b),q0) if b else 1.0
        return fa<=(1-q0*q0/2)*fb+1e-12
    E=[(u,v) for u in range(N) for v in range(u+1,N) if a[u]>>v&1]
    sd=min(bin((a[u]^a[v])&~((1<<u)|(1<<v))).count('1') for u,v in E)
    if not any(ok(u,v) for u,v in E if bin((a[u]^a[v])&~((1<<u)|(1<<v))).count('1')==sd): rule_fail["symdiff"]+=1
    deg=[bin(x).count('1') for x in a]; dmin=min(d for d in deg if d>0)
    cands=[(u,v) for u,v in E if min(deg[u],deg[v])==dmin]
    mm=min(max(deg[u],deg[v]) for u,v in cands)
    if not any(ok(u,v) for u,v in cands if max(deg[u],deg[v])==mm): rule_fail["mindeg"]+=1
print(f"all {tot} graphs on 6 vertices: min over q in (0,1] of g = {ming:.6f} (C1377 <=> g >= 1); graphs with g not monotone in q: {nonmono}")
print(f"pivot-rule failures at q = 2e^(-2): {rule_fail}")
def show(name,N,E):
    a=adj_from(N,E); g=g_curve(a)
    print(f"{name:18s} g at q=0.1,0.27,0.5,0.8,1: "+", ".join(f"{g[i]:.4f}" for i in [1,4,9,15,19])+f"  monotone: {all(g[i+1]>=g[i]-1e-9 for i in range(19))}")
for n in [5,8,11]: show(f"cycle C{n}",n,[(i,(i+1)%n) for i in range(n)])
show("grid 3x4",12,[(4*i+j,4*i+j+1) for i in range(3) for j in range(3)]+[(4*i+j,4*(i+1)+j) for i in range(2) for j in range(4)])
random.seed(1465)
for t in range(3):
    N=11; E=[e for e in itertools.combinations(range(N),2) if random.random()<0.35]; show(f"G(11,0.35) #{t}",N,E)
