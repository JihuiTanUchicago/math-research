# Round 1468: injection proof of (REC). For a pivot (u,v), S0 inside the rest, y = rank(A2_S0)/2, X0 = rank(A_S0)/2, Xu, Xv likewise.
# (REC) per level j reduces to: weight of bad S0 (X0 = y-1) at y = j is <= weight of surplus at y = j-1, with exact weight match for S0' = S0 - w.
# Test: a matching from bad S0 to S0 - w (w in S0) with y(S0 - w) = y(S0) - 1 and capacity = number of surplus vertices in {u,v} (Xu or Xv = y+1).
import itertools, sys, io, contextlib
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
def analyse(a,u,v):
    N=len(a); rest=[i for i in range(N) if i not in (u,v)]; b,_=schur(a,u,v)
    info={}
    for m in range(1<<len(rest)):
        S0=[rest[i] for i in range(len(rest)) if m>>i&1]; idx=[i for i in range(len(rest)) if m>>i&1]
        y=sub_rank(b,idx)//2; x0=sub_rank(a,S0)//2; xu=sub_rank(a,S0+[u])//2; xv=sub_rank(a,S0+[v])//2
        info[frozenset(S0)]=(y,x0,(xu==y+1)+(xv==y+1))
    bad=[S for S,(y,x0,c) in info.items() if x0==y-1]
    cap={S:c for S,(y,x0,c) in info.items() if c>0}
    # bipartite b-matching via simple augmenting paths
    match={}; load={S:0 for S in cap}
    def cand(S): return [S-{w} for w in S if (S-{w}) in cap and info[S-{w}][0]==info[S][0]-1]
    def augment(B,seen):
        for T in cand(B):
            if T in seen: continue
            seen.add(T)
            if load[T]<cap[T]: match[B]=T; load[T]+=1; return True
            for B2,T2 in list(match.items()):
                if T2==T and augment(B2,seen):
                    match[B]=T; return True
        return False
    ok=all(augment(B,set()) for B in bad)
    return ok, len(bad)
N=6; pairs=list(itertools.combinations(range(N),2)); tot=0; rule_fail=0; any_fail=0; maxbad=0
for code in range(1,1<<len(pairs)):
    a=adj_from(N,[pairs[t] for t in range(len(pairs)) if code>>t&1])
    if sub_rank(a,list(range(N)))==0: continue
    tot+=1; deg=[bin(x).count('1') for x in a]; E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    dmin=min(d for d in deg if d>0); cands=[(x,y) for x,y in E if min(deg[x],deg[y])==dmin]
    mm=min(max(deg[x],deg[y]) for x,y in cands); rule=[(x,y) for x,y in cands if max(deg[x],deg[y])==mm]
    res=[analyse(a,x,y) for x,y in rule]; maxbad=max(maxbad,max(nb for _,nb in res))
    if not any(ok for ok,_ in res):
        rule_fail+=1
        if not any(analyse(a,x,y)[0] for x,y in E): any_fail+=1
print(f"6 vertices: {tot} graphs; injection fails for every min-degree-rule pivot in {rule_fail} graphs; for every pivot in {any_fail}; max bad sets per pivot {maxbad}")
