# Round 1486: generating-function certificate for C1392. With D_j(U) = q(1-q) A_j(U) + (1-q)^2 B_j(U) (integers A, B), q = t/(1+t):
#   (1+t)^N F_j = sum over U of A_j(U) t^(|U|-1) + B_j(U) t^(|U|-2),  so  c_m = sum_{|U|=m+1} A_j(U) + sum_{|U|=m+2} B_j(U).
# All c_m >= 0 certifies F_j(q) >= 0 for every q in [0,1]. Test on all graphs with <= 6 vertices and random 7-8-vertex graphs.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
def coeffs(a):
    N=len(a); r={m:sub_rank(a,[i for i in range(N) if m>>i&1]) for m in range(1<<N)}; R=r[(1<<N)-1]//2; out=[]
    for j in range(1,R+1):
        c=[0]*(N+1)
        for U in range(1<<N):
            Ul=[i for i in range(N) if U>>i&1]; s=len(Ul); A=0; B=0; base=1 if r[U]-2>=2*j else 0
            for u,v in itertools.combinations(Ul,2):
                if not a[u]>>v&1: continue
                A+=(r[U&~(1<<v)]>=2*j)+(r[U&~(1<<u)]>=2*j)-2*base
                B+=(r[U&~(1<<u)&~(1<<v)]>=2*j)-base
            if s>=1: c[s-1]+=A
            if s>=2: c[s-2]+=B
        out.append(c)
    return out
def survey(graphs,label):
    tot=0; neg=0; ex=None
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        tot+=1; cs=coeffs(a)
        if any(x<0 for c in cs for x in c):
            neg+=1
            if ex is None: ex=(a,cs)
    print(f"{label}: {tot} graphs; graphs with a negative t-coefficient: {neg}")
    if ex: print("   example: masks",ex[0],"coefficients per j:",ex[1])
for N in range(2,7):
    P=list(itertools.combinations(range(N),2))
    survey((adj_from(N,[P[t] for t in range(len(P)) if code>>t&1]) for code in range(1,1<<len(P))),f"{N} vertices (all)")
random.seed(1486)
for N,c in [(7,1500),(8,400)]:
    P=list(itertools.combinations(range(N),2))
    survey((adj_from(N,[e for e in P if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(c)),f"{N} vertices ({c} random)")
survey([[396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140],[498,337,464,448,455,385,159,381,191]],"F245/F246 graphs (9 vertices)")
