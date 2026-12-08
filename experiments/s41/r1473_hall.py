# Round 1473: exact maximum b-matching test of C1387 (Hall condition) for (REC) injections.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank
    from r1472_canon import data, pivots
def full_matching(a,u,v):
    D=data(a,u,v); bad=[S for S,(y,x0,c) in D.items() if x0==y-1]
    adjl={S:[S-{w} for w in S if D[S-{w}][0]==D[S][0]-1 and D[S-{w}][2]>0] for S in bad}
    cap={}; 
    for S in bad:
        for T in adjl[S]: cap[T]=D[T][2]
    slots=[(T,i) for T in cap for i in range(cap[T])]; owner={}
    def aug(S,seen):
        for T in adjl[S]:
            for i in range(cap[T]):
                key=(T,i)
                if key in seen: continue
                seen.add(key)
                if key not in owner or aug(owner[key],seen): owner[key]=S; return True
        return False
    matched=sum(aug(S,set()) for S in bad)
    return matched==len(bad), len(bad)
def survey(graphs,label):
    tot=0; rule_fail=0; all_fail=0; maxbad=0; bad_pivots=0; pivots_tot=0
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        tot+=1; N=len(a)
        rp=pivots(a); okr=False
        for (u,v) in rp:
            ok,nb=full_matching(a,u,v); maxbad=max(maxbad,nb); okr=okr or ok
        rule_fail+= not okr
        E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
        res=[full_matching(a,x,y)[0] for x,y in E]; pivots_tot+=len(res); bad_pivots+=res.count(False)
        all_fail+= not any(res)
    print(f"{label}: {tot} graphs; min-degree rule fails Hall in {rule_fail}; no pivot satisfies Hall in {all_fail}; failing pivots {bad_pivots}/{pivots_tot}; max bad sets {maxbad}")
random.seed(1473); p7=list(itertools.combinations(range(7),2)); p8=list(itertools.combinations(range(8),2))
survey((adj_from(7,[e for e in p7 if random.random()<random.choice([0.25,0.4,0.55,0.7])]) for _ in range(2500)),"7 vertices (2500 random)")
cyc=lambda n:adj_from(n,[(i,(i+1)%n) for i in range(n)])
wheel=lambda n:adj_from(n,[(i,(i+1)%(n-1)) for i in range(n-1)]+[(i,n-1) for i in range(n-1)])
comp=lambda n:adj_from(n,[e for e in itertools.combinations(range(n),2) if not (e[0]%2==0 and e[1]==e[0]+1)])
survey([cyc(7),cyc(8),wheel(7),wheel(8),comp(8)],"structured (C7, C8, W7, W8, K8 minus matching)")
survey((adj_from(8,[e for e in p8 if random.random()<random.choice([0.25,0.4,0.55])]) for _ in range(250)),"8 vertices (250 random)")
