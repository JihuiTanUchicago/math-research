# R136 reduction: 3-SAT -> max non-surrounding independent set on a subcubic properly 3-edge-coloured graph,
# realised as a degree-2 tight support. Claim: OPT = sum_x m_x + 3*#clauses iff the formula is satisfiable,
# where variable x with k occurrences gets an even cycle of length 4k (m_x = 2k).
import itertools, random, numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds
def colour_cycle(L, req):
    # proper edge colouring col[i] of edge (i,i+1 mod L) with prescribed free colour req[pos] at vertices
    col=[0]*L
    def ok(i,c):
        if i>0 and col[i-1]==c: return False
        if i==L-1 and col[0]==c: return False
        for pos in (i,(i+1)%L):
            if pos in req:
                other = col[pos-1] if pos==i else None
                if c==req[pos]: return False
        if i>0 and i in req and {col[i-1],c}|{req[i]}!={1,2,3}: return False
        if i==L-1 and 0 in req and {c,col[0]}|{req[0]}!={1,2,3}: return False
        return True
    def bt(i):
        if i==L: return True
        for c in (1,2,3):
            if ok(i,c):
                col[i]=c
                if bt(i+1): return True
        col[i]=0; return False
    assert bt(0); return col
def build(nvar, clauses, direct=True):
    occ={x:[] for x in range(nvar)}
    for ci,cl in enumerate(clauses):
        for li,lit in enumerate(cl): occ[abs(lit)-1].append((ci,li,lit>0))
    V=[]; E=[]
    def nv(name): V.append(name); return len(V)-1
    attach={}
    for x in range(nvar):
        k=len(occ[x])
        if k==0: continue
        L=4*k; cyc=[nv(('v',x,i)) for i in range(L)]; req={}
        for j,(ci,li,pos) in enumerate(occ[x]):
            p=4*j+(1 if pos else 0); attach[(ci,li)]=cyc[p]; req[p]=li+1
        col=colour_cycle(L,req)
        for i in range(L): E.append((cyc[i],cyc[(i+1)%L],col[i]))
    for ci,cl in enumerate(clauses):
        c=nv(('c',ci))
        for li in range(3): E.append((c,attach[(ci,li)],li+1))
    return V,E
def opt(V,E):
    n=len(V); A=[]; lo=[]; hi=[]
    nb={v:[] for v in range(n)}
    for u,v,_ in E: nb[u].append(v); nb[v].append(u)
    for u,v,_ in E:
        r=np.zeros(n); r[u]=r[v]=1; A.append(r); hi.append(1); lo.append(-np.inf)
    for v in range(n):
        if len(nb[v])==3:
            r=np.zeros(n); r[nb[v]]=1; A.append(r); hi.append(2); lo.append(-np.inf)
    res=milp(c=-np.ones(n),constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(n),bounds=Bounds(0,1))
    return round(-res.fun)
def sat(nvar,clauses):
    return any(all(any((a[abs(l)-1] if l>0 else not a[abs(l)-1]) for l in cl) for cl in clauses) for a in itertools.product([0,1],repeat=nvar))
def support(V,E):
    # cells = vertices; coordinate f value = edge id if an edge of colour f is incident, else a private value
    cells=[]
    inc={v:{} for v in range(len(V))}
    for eid,(u,v,col) in enumerate(E): inc[u][col]=('e',eid); inc[v][col]=('e',eid)
    for v in range(len(V)):
        cells.append(tuple(inc[v].get(f,('priv',v)) for f in (1,2,3)))
    return cells
if __name__=="__main__":
    src=open('r635_selfcheck.py').read(); exec('def tight'+src.split('def tight')[1].split('def antichain_proj')[0])
    rng=random.Random(644); ok=tot=0; tightok=0; nsat=0
    for t in range(80):
        nvar=rng.randint(3,5); m=rng.randint(4,4*nvar+6)
        clauses=[tuple((v+1)*rng.choice([1,-1]) for v in rng.sample(range(nvar),3)) for _ in range(m)]
        V,E=build(nvar,clauses)
        # proper colouring check
        from collections import Counter
        assert all(c<=1 for c in Counter((u,col) for u,v,col in E).values()) and all(c<=1 for c in Counter((v,col) for u,v,col in E).values())
        target=sum(2*sum(1 for cl in clauses for l in cl if abs(l)-1==x) for x in range(nvar))
        o=opt(V,E); s=sat(nvar,clauses); nsat+=s
        tot+=1; ok+= ((o==target)==s) and o<=target
        tightok+=tight(support(V,E))
    print(f"OPT == target iff satisfiable (and OPT <= target): {ok}/{tot}  (satisfiable: {nsat}); supports tight: {tightok}/{tot}")
