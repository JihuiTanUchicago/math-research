# Test the toggling lemma: in a reduced pattern, for p rank-2 off the owner cycles, if the component of p's edge in
# H_c' (graph on b-values: edges = type-c groups and rank-2 groups) or H_b' (dual) is a cycle, it consists of p and
# possibly o_p, and then o_p has the graph's type.
import sys, itertools, random
sys.path.insert(0,'experiments/s22')
from r877_pat import matchings, support, linear_ok, connected, tight, pattern_sat
from r876_rule import pims
def comp_cycle(edges, start):
    # edges: dict group -> (u,v); return list of groups in the component of 'start' if it is a cycle, else None
    adj={}
    for g,(u,v) in edges.items():
        adj.setdefault(u,[]).append(g); adj.setdefault(v,[]).append(g)
    seen={start}; stack=[start]; verts=set()
    while stack:
        g=stack.pop(); u,v=edges[g]
        for w in (u,v):
            verts.add(w)
            for h in adj[w]:
                if h not in seen: seen.add(h); stack.append(h)
    # a connected max-degree-2 multigraph is a cycle iff #edges == #vertices
    return sorted(seen) if len(seen)==len(verts) else None
FREEONLY=False
FORCEDCHECK=False
BOTHCHECK=False
def check(cells,d,sol):
    t=sol['type']; ip=sol['i']; own={ip[g]:g for g in range(d)}
    R2=[p for p in range(d) if t[p]=='R2']
    j={p:[k for k in sol['S'][p] if k!=ip[p]][0] for p in R2}; owner={p:own[j[p]] for p in R2}
    oncyc=set()
    for p in R2:
        q=p; seen=[]
        while q in R2 and q not in seen: seen.append(q); q=owner[q]
        if q in seen: oncyc|=set(seen[seen.index(q):])
    def van(x): return not sol['b'][cells[x][1]] or not sol['c'][cells[x][2]]
    def badcell(x):
        g=x//2
        if van(x) or t[g] not in ('b','c'): return False
        f=1 if t[g]=='c' else 2; other='b' if t[g]=='c' else 'c'
        return any(y!=x and cells[y][f]==cells[x][f] and t[y//2]==other and not van(y) for y in range(2*d))
    def free(g): return not any(van(x) or badcell(x) for x in (2*g,2*g+1))
    bad=[]; both={}
    for gtype,f in (('c',1),('b',2)):
        edges={g:(cells[2*g][f],cells[2*g+1][f]) for g in range(d) if t[g] in (gtype,'R2')}
        for p in R2:
            if p in oncyc: continue
            cyc=comp_cycle(edges,p)
            if cyc is None: continue
            if BOTHCHECK:
                if owner[p] in R2 or any(t[g]=='R2' for g in cyc if g!=p): continue
                both.setdefault(p,set()).add(gtype); continue
            if FORCEDCHECK:
                if owner[p] in R2 or any(t[g]=='R2' for g in cyc if g!=p): continue
                forced=[g for g in cyc if g!=p and not free(g)]
                if any(g!=owner[p] for g in forced): bad.append(('forced',gtype,p,cyc,owner[p],forced))
                continue
            if FREEONLY and not all(free(g) for g in cyc if t[g]!='R2'): continue
            others=[g for g in cyc if g!=p]
            ok = others==[] or (others==[owner[p]] and t[owner[p]]==gtype)
            if not ok: bad.append((gtype,p,cyc,owner[p],[t[g] for g in cyc]))
    if BOTHCHECK:
        for p,ts in both.items():
            if len(ts)==2: bad.append(('both',p))
    return bad
if __name__=="__main__":
    import builtins
    d=int(sys.argv[1]); mode=sys.argv[2]; K=int(sys.argv[3]); pim=sys.argv[4]; globals()['FREEONLY']=len(sys.argv)>5 and sys.argv[5]=='free'; globals()['FORCEDCHECK']=len(sys.argv)>5 and sys.argv[5]=='forced'; globals()['BOTHCHECK']=len(sys.argv)>5 and sys.argv[5]=='both'
    M=list(matchings(2*d)); seen=set(); st=dict(sup=0,pat=0,cyc=0,bad=0)
    pairs=itertools.product(M,M) if mode=='all' else ((random.choice(M),random.choice(M)) for _ in range(int(mode)))
    for mb,mc in pairs:
        if any(a//2==b//2 for a,b in mb+mc): continue
        cells=support(d,mb,mc)
        if tuple(cells) in seen or not linear_ok(cells) or not connected(cells): continue
        seen.add(tuple(cells))
        if pim=='pim' and not pims(cells,d): continue
        if not tight(cells): continue
        st['sup']+=1; blocks=[]
        for _ in range(K):
            sol=pattern_sat(cells,d,blocks=blocks)
            if not sol: break
            blocks.append(sol); st['pat']+=1
            b=check(cells,d,sol)
            if b:
                st['bad']+=1
                if st['bad']<=3: print('BAD',cells,sol,b,flush=True)
    print(d,st,flush=True)
