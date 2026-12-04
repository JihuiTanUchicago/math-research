# Round 925: the R136 / Appendix A construction with the variable-cycle colouring chosen so that every segment between
# consecutive attachments contains a colour-1 edge. Claim: then the (b, c)-graph (colours 2, 3) of Z(phi) is a forest.
# Test: random 3-CNF formulas; check proper colouring, the attachment rule, linear degree two, tight, (b,c) acyclic.
import sys, random, itertools, time
from collections import Counter, defaultdict
sys.path.insert(0,'review866')
from pat import tight
rng=random.Random(int(sys.argv[1])); N=int(sys.argv[2]); st=Counter()
def seg_colour(a,b,m):
    # colours for m interior edges, consecutive distinct, first != a, last != b, colour 1 present among a,interior,b
    for cols in itertools.product((1,2,3),repeat=m):
        seq=(a,)+cols+(b,)
        if all(seq[i]!=seq[i+1] for i in range(len(seq)-1)) and 1 in seq: return list(cols)
    return None
def build(nv,nc):
    clauses=[]
    for _ in range(nc):
        vs=rng.sample(range(nv),3); clauses.append([(v,rng.random()<0.5) for v in vs])
    occ=defaultdict(list)
    for ci,cl in enumerate(clauses):
        for li,(v,pos) in enumerate(cl): occ[v].append((ci,li+1,pos))
    edges=[]; vert_edges=defaultdict(dict)   # vertex -> colour -> edge id
    def add_edge(u,w,c):
        eid=len(edges); edges.append((u,w,c))
        assert c not in vert_edges[u] and c not in vert_edges[w], 'improper'
        vert_edges[u][c]=eid; vert_edges[w][c]=eid
    for v,oc in occ.items():
        k=len(oc); n=4*k; att={}
        for j,(ci,li,pos) in enumerate(oc): att[4*j+1 if pos else 4*j]=(ci,li)
        col=[None]*n   # col[i] colour of edge e_i = v_i v_{i+1}
        ps=sorted(att)
        for p in ps:
            r=att[p][1]; o=[c for c in (1,2,3) if c!=r]
            col[(p-1)%n],col[p]=o if rng.random()<0.5 else o[::-1]
        for idx,p in enumerate(ps):
            q=ps[(idx+1)%len(ps)]; m=(q-1-p)%n-1   # interior edges e_{p+1} .. e_{q-2}
            if len(ps)==1: m=n-2
            cols=seg_colour(col[p],col[(q-1)%n],m)
            if cols is None: return None
            for t,c in enumerate(cols): col[(p+1+t)%n]=c
        for i in range(n): add_edge(('x',v,i),('x',v,(i+1)%n),col[i])
        for p,(ci,li) in att.items(): add_edge(('c',ci),('x',v,p),li)
    verts=list(vert_edges); cells=[]; priv=0
    for u in verts:
        cell=[]
        for f in (1,2,3):
            if f in vert_edges[u]: cell.append(('e',vert_edges[u][f]))
            else: priv+=1; cell.append(('p',priv))
        cells.append(tuple(cell))
    return cells
def acyclic23(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
T0=time.time()
for it in range(N):
    nv=rng.randint(3,6); nc=rng.randint(1,4)
    try: cells=build(nv,nc)
    except AssertionError: st['improper colouring']+=1; continue
    if cells is None: st['segment colouring failed']+=1; continue
    deg=max(max(Counter(c[f] for c in cells).values()) for f in range(3))
    lin=all(sum(x[f]==y[f] for f in range(3))<=1 for x,y in itertools.combinations(cells,2))
    st[('deg<=2',deg<=2,'linear',lin)]+=1
    st[('(b,c) acyclic',acyclic23(cells))]+=1
    if it<60: st[('tight (first 60)',tight(cells))]+=1
print('time',round(time.time()-T0)); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
