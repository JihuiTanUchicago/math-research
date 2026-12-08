# Round 1472: canonical maps for C1384: bad S0 -> S0 - w for a rule-chosen w; test validity (y drops by 1, surplus at S0 - w)
# and injectivity with capacities, for the min-degree pivot rule, on all graphs with 6 vertices and sampled graphs with 7 vertices.
import itertools, sys, io, contextlib, random
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
def data(a,u,v):
    N=len(a); rest=[i for i in range(N) if i not in (u,v)]; b,_=schur(a,u,v); pos={x:i for i,x in enumerate(rest)}; D={}
    for m in range(1<<len(rest)):
        S0=frozenset(rest[i] for i in range(len(rest)) if m>>i&1)
        y=sub_rank(b,[pos[x] for x in S0])//2; x0=sub_rank(a,list(S0))//2
        xu=sub_rank(a,list(S0)+[u])//2; xv=sub_rank(a,list(S0)+[v])//2
        D[S0]=(y,x0,(xu==y+1)+(xv==y+1))
    return D
def rules(a,u,v,S0):
    cand=sorted(S0)
    nu=[w for w in cand if a[u]>>w&1]; nv=[w for w in cand if a[v]>>w&1]
    return {"min u-neighbour":nu[:1],"min v-neighbour":nv[:1],"min (u or v)-neighbour":sorted(set(nu)|set(nv))[:1],
            "min u-neighbour else v":(nu or nv)[:1],"any valid (greedy smallest)":cand}
def check(a,u,v):
    D=data(a,u,v); bad=[S for S,(y,x0,c) in D.items() if x0==y-1]; res={}
    for name in rules(a,u,v,frozenset()):
        load={}; ok=True
        for S in sorted(bad,key=lambda s:sorted(s)):
            y=D[S][0]; chosen=None
            for w in rules(a,u,v,S)[name]:
                T=S-{w}
                if D[T][0]==y-1 and D[T][2]>0 and load.get(T,0)<D[T][2]: chosen=T; break
            if chosen is None: ok=False; break
            load[chosen]=load.get(chosen,0)+1
        res[name]=ok
    return res,len(bad)
def pivots(a):
    N=len(a); deg=[bin(x).count('1') for x in a]; E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    dmin=min(d for d in deg if d>0); c=[(x,y) for x,y in E if min(deg[x],deg[y])==dmin]; mm=min(max(deg[x],deg[y]) for x,y in c)
    return [(x,y) for x,y in c if max(deg[x],deg[y])==mm]
def survey(graphs,label):
    fails={}; tot=0; withbad=0
    for a in graphs:
        if sub_rank(a,list(range(len(a))))==0: continue
        tot+=1; per={}
        for (u,v) in pivots(a):
            r,nb=check(a,u,v)
            if nb: withbad+=1
            for k2,ok in r.items(): per[k2]=per.get(k2,False) or ok
        for k2,ok in per.items(): fails[k2]=fails.get(k2,0)+(not ok)
    print(f"{label}: {tot} graphs ({withbad} rule pivots with bad sets); graphs where no rule-pivot works, per canonical map: {fails}")
N=6; pairs=list(itertools.combinations(range(N),2))
survey((adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1]) for code in range(1,1<<len(pairs))),"6 vertices (all)")
random.seed(1472); pairs7=list(itertools.combinations(range(7),2))
survey((adj_from(7,[e for e in pairs7 if random.random()<random.choice([0.3,0.5,0.7])]) for _ in range(1500)),"7 vertices (1500 random)")
