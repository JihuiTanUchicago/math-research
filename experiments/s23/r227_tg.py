import itertools, random, sys
random.seed(int(sys.argv[1]))
def nu_cells(cells):
    best=0
    def rec(i,used,cnt):
        nonlocal best
        if cnt+len(cells)-i<=best: return
        if i==len(cells): best=max(best,cnt); return
        c=cells[i]
        if all(c[f] not in used[f] for f in range(len(c))):
            for f in range(len(c)): used[f].add(c[f])
            rec(i+1,used,cnt+1)
            for f in range(len(c)): used[f].discard(c[f])
        rec(i+1,used,cnt)
    rec(0,[set() for _ in cells[0]],0); return best
def nu_graph(E):
    best=0
    for r in range(len(E),0,-1):
        for S in itertools.combinations(E,r):
            vs=[v for e in S for v in e]
            if len(set(vs))==2*r: return r
    return 0
bad=0;tot=0
for t in range(300):
    n=random.randint(3,8); col={v:random.randrange(3) for v in range(n)}
    E=[(u,v) for u in range(n) for v in range(u+1,n) if col[u]!=col[v] and random.random()<0.5]
    if not E: continue
    cells=[]
    for idx,(u,v) in enumerate(E):
        c=[None]*3; c[col[u]]=('v',u); c[col[v]]=('v',v); c[3-col[u]-col[v]]=('p',idx)
        cells.append(tuple(c))
    a=nu_cells(cells); b=nu_graph(E); tot+=1
    # matching sub-box diagonal check
    for r in range(len(E),0,-1):
        found=None
        for S in itertools.combinations(range(len(E)),r):
            vs=[v for i in S for v in E[i]]
            if len(set(vs))==2*r: found=S;break
        if found: break
    J=[set(cells[i][f] for i in found) for f in range(3)]
    inbox=[i for i,c in enumerate(cells) if all(c[f] in J[f] for f in range(3))]
    if a!=b or sorted(inbox)!=sorted(found): bad+=1; print("BAD",E,col,a,b)
print("graphs",tot,"bad",bad)
