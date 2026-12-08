# Round 1480: structure-based pivot rules for the Hall/injection step: argmin of (fill edges), (number of bad sets), (bad weight at q=2e^-2),
# with ties broken by smallest index; success = the selected pivot satisfies Hall (exact b-matching).
import itertools, sys, io, contextlib, random, math, time
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
    from r1472_canon import data
    from r1473_hall import full_matching
q=2*math.exp(-2)
def invariants(a,u,v):
    _,fill=schur(a,u,v); D=data(a,u,v); bad=[S for S,(y,x0,c) in D.items() if x0==y-1]
    N=len(a); return {"fill":fill,"nbad":len(bad),"wbad":sum(q**len(S)*(1-q)**(N-2-len(S)) for S in bad)}
rules=["fill","nbad","wbad","fill_then_wbad"]
def survey(graphs,label):
    fails={r:0 for r in rules}; tot=0; t0=time.time()
    for a in graphs:
        N=len(a)
        if sub_rank(a,list(range(N)))==0: continue
        E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]; tot+=1
        inv={e:invariants(a,*e) for e in E}; cache={}
        def good(e):
            if e not in cache: cache[e]=full_matching(a,*e)[0]
            return cache[e]
        for r in rules:
            key=(lambda e:(inv[e]["fill"],inv[e]["wbad"])) if r=="fill_then_wbad" else (lambda e:inv[e][r])
            fails[r]+= not good(min(E,key=key))
    print(f"{label}: {tot} graphs; selected pivot fails Hall: {fails}; {time.time()-t0:.0f}s")
N=6; pairs=list(itertools.combinations(range(N),2))
survey((adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs),3)),"6 vertices (every 3rd)")
random.seed(1480)
for N,cnt in [(7,600),(8,300)]:
    P=list(itertools.combinations(range(N),2))
    survey((adj_from(N,[e for e in P if random.random()<random.choice([0.25,0.4,0.55,0.7])]) for _ in range(cnt)),f"{N} vertices ({cnt} random)")
F245=[[396,368,409,245,46,410,394,109,103],[108,196,499,385,100,213,183,366,140]]
survey(F245,"the two F245 graphs")
P=list(itertools.combinations(range(9),2))
survey((adj_from(9,[e for e in P if random.random()<random.choice([0.25,0.4,0.55,0.7])]) for _ in range(120)),"9 vertices (120 random)")
