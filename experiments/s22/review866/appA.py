import itertools, random
from fractions import Fraction
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType
def build(phi):
    # phi: list of clauses, each list of 3 nonzero ints (distinct vars)
    occ={}
    for ci,cl in enumerate(phi):
        for li,l in enumerate(cl):
            occ.setdefault(abs(l),[]).append((ci,li,l>0))
    verts=[]; vid={}
    def V(key):
        if key not in vid: vid[key]=len(verts); verts.append(key)
        return vid[key]
    edges=[]  # (u,v,colour or None,key)
    att={}  # (ci,li)->vertex
    cyc={}
    for x,lst in occ.items():
        k=len(lst); n=4*k
        vs=[V(('cyc',x,i)) for i in range(n)]
        cyc[x]=vs
        for j,(ci,li,pos) in enumerate(lst):
            att[(ci,li)]=vs[4*j+1 if pos else 4*j]
    for ci in range(len(phi)): V(('cl',ci))
    # colouring
    col={}
    adj={v:[] for v in range(len(verts))}
    E=[]
    def addedge(u,v,c):
        e=len(E); E.append((u,v)); col[e]=c; adj[u].append(e); adj[v].append(e); return e
    for ci,cl in enumerate(phi):
        for li in range(3):
            addedge(vid[('cl',ci)],att[(ci,li)],li+1)
    attcol={att[k]:k[1]+1 for k in att}
    for x,vs in cyc.items():
        n=len(vs)
        ce=[addedge(vs[i],vs[(i+1)%n],None) for i in range(n)]
        # edges e_i = v_i v_{i+1}; vertex v_i has edges e_{i-1}, e_i
        A=[i for i in range(n) if vs[i] in attcol]
        for i in A:
            r=attcol[vs[i]]; o=[c for c in (1,2,3) if c!=r]
            col[ce[(i-1)%n]]=o[0]; col[ce[i]]=o[1]
        # fill paths between consecutive attachments
        for t,i in enumerate(A):
            j=A[(t+1)%len(A)]
            # path edges ce[i], ce[i+1],..., ce[j-1] (cyclic); first and last fixed
            idx=[]; s=i
            while True:
                idx.append(ce[s%n]); s+=1
                if s%n==j: break
            dlen=len(idx); assert dlen>=3, dlen
            a=col[idx[0]]; bb=col[idx[-1]]
            for m in range(1,dlen-1):
                prev=col[idx[m-1]]
                if m==dlen-2: col[idx[m]]=min(c for c in (1,2,3) if c not in (prev,bb))
                else: col[idx[m]]=min(c for c in (1,2,3) if c!=prev)
    # check proper
    for v in adj:
        cs=[col[e] for e in adj[v]]; assert len(cs)==len(set(cs)) and len(cs)<=3, (v,cs)
    # cells
    cells=[]
    for v in range(len(verts)):
        cell=[]
        for f in (1,2,3):
            es=[e for e in adj[v] if col[e]==f]
            cell.append(('e',es[0]) if es else ('priv',v,f))
        cells.append(tuple(cell))
    return verts,E,adj,cells,cyc,att,occ
def is_tight(cells):
    # solve linear system over Q generically: random rational solution of nullspace
    import sympy as sp
    vals=[sorted(set(c[f] for c in cells),key=str) for f in range(3)]
    idx={}; n=0
    for f in range(3):
        for v in vals[f]: idx[(f,v)]=n; n+=1
    M=sp.zeros(len(cells),n)
    for r,c in enumerate(cells):
        for f in range(3): M[r,idx[(f,c[f])]]=1
    N=M.nullspace()
    # tight iff for each coordinate, distinct values are distinct linear forms on nullspace
    for f in range(3):
        rows=[tuple(vec[idx[(f,v)]] for vec in N) for v in vals[f]]
        if len(set(rows))<len(rows): return False
    return True
def nu_ind_atleast(cells,k):
    n=len(cells)
    val={}
    for i,c in enumerate(cells):
        for f in range(3): val.setdefault((f,c[f]),[]).append(i)
    cl=[]
    for (f,v),cs in val.items():
        assert len(cs)<=2
        if len(cs)==2: cl.append([-(cs[0]+1),-(cs[1]+1)])
    for i,c in enumerate(cells):
        nb=[]
        for f in range(3):
            o=[j for j in val[(f,c[f])] if j!=i]
            if not o: nb=None;break
            nb.append(o[0])
        if nb: cl.append([i+1]+[-(j+1) for j in nb])
    enc=CardEnc.atleast(lits=list(range(1,n+1)),bound=k,top_id=n,encoding=EncType.seqcounter)
    s=Glucose4(bootstrap_with=cl+enc.clauses); r=s.solve(); s.delete(); return r
def satisfiable(phi):
    s=Glucose4(bootstrap_with=[list(c) for c in phi]); r=s.solve(); s.delete(); return r
random.seed(1)
tests=[]
# all 8 sign patterns on 3 vars: unsat
tests.append([[s1*1,s2*2,s3*3] for s1 in (1,-1) for s2 in (1,-1) for s3 in (1,-1)])
tests.append([[1,2,3]])
for _ in range(40):
    nv=random.randint(3,5); m=random.randint(1,14)
    phi=[]
    for _ in range(m):
        vs=random.sample(range(1,nv+1),3); phi.append([v*random.choice((1,-1)) for v in vs])
    tests.append(phi)
for phi in tests:
    verts,E,adj,cells,cyc,att,occ=build(phi)
    t=sum(2*len(l) for l in occ.values())
    # linear & degree two
    val={}
    for i,c in enumerate(cells):
        for f in range(3): val.setdefault((f,c[f]),[]).append(i)
    assert all(len(v)<=2 for v in val.values())
    for i,j in itertools.combinations(range(len(cells)),2):
        assert sum(cells[i][f]==cells[j][f] for f in range(3))<=1
    tight=is_tight(cells)
    a=nu_ind_atleast(cells,t); b=nu_ind_atleast(cells,t+1); s=satisfiable(phi)
    ok = tight and (not b) and (a==s)
    print(len(phi),len(cells),'tight',tight,'nu>=t',a,'nu>=t+1',b,'sat',s,'OK' if ok else 'FAIL')
