import itertools
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
x1,x2,x3,u1,u2,u3=[1<<i for i in range(6)]; nm={1:'x1',2:'x2',4:'x3',8:'u1',16:'u2',32:'u3'}
T={x1|u1|u2,x2|u2|u3,x3|u1|u3}
lin=lambda c:{1<<i for i in range(6) if c>>i&1}
fmt=lambda S:' + '.join(''.join(nm[1<<i] for i in range(6) if m>>i&1) for m in sorted(S)) or '0'
best=None
L0={u1,u2}; M0={u1,u3}; B0={x1|u1,x2|u2}; A0={x2|u2,x3|u1}
for (l,m,Bp,Ap,tag) in ((L0,M0,B0,A0,'l=u1+u2, m=u1+u3'),(L0,L0^M0,B0^A0,A0,'l=u1+u2, m=u2+u3'),(L0^M0,M0,B0,A0^B0,'l=u2+u3, m=u1+u3')):
    assert pm(l,Bp)^pm(m,Ap)==T
    for cp,cq,cr in itertools.product(range(64),repeat=3):
        p,q,r=lin(cp),lin(cq),lin(cr)
        B=Bp^pm(l,p)^pm(m,q); A=Ap^pm(m,r)^pm(l,q)
        if not pm(A,B):
            w=len(A)+len(B)
            if best is None or w<best[0]: best=(w,A,B,l,m,tag)
if best:
    w,A,B,l,m,tag=best; a=1<<6
    assert pm(l,B)^pm(m,A)==T
    print('triangle:',tag); print(' A =',fmt(A)); print(' B =',fmt(B)); print(' a*T == (a l + A)(a m + B):',pm({a},T)==pm(pm({a},l)^A,pm({a},m)^B))
else: print('no decomposition on the killer <u1+u2,u1+u3>')
# exhaustive check on 6 and 7 vertices: nu <= 2 and stc >= 3 implies contains C5
def check(V):
    E=list(itertools.combinations(range(V),2)); ne=len(E); star=[sum(1<<i for i,e in enumerate(E) if v in e) for v in range(V)]
    tris=[sum(1<<E.index(p) for p in itertools.combinations(t,2)) for t in itertools.combinations(range(V),3)]
    c5=set()
    for p in itertools.permutations(range(V),5):
        if p[0]==min(p) and p[1]<p[4]: c5.add(sum(1<<E.index(tuple(sorted((p[i],p[(i+1)%5])))) for i in range(5)))
    c5=list(c5); dis=[[not set(E[i])&set(E[j]) for j in range(ne)] for i in range(ne)]
    covers=[a|b for a in star for b in star]
    bad=0;cnt=0
    for g in range(1,1<<ne):
        es=[i for i in range(ne) if g>>i&1]
        # nu >= 3 ?
        if len(es)>=3 and any(dis[i][j] and dis[i][k] and dis[j][k] for i,j,k in itertools.combinations(es,3)): continue
        if any(g&~c==0 for c in covers): continue
        tin=[t for t in tris if t&~g==0]
        if any((g&~t)&~s==0 for t in tin for s in star): continue
        if any(g&~(t|t2)==0 for t in tin for t2 in tin): continue
        cnt+=1
        if not any(c&~g==0 for c in c5): bad+=1
    print('V =',V,': labelled graphs with nu <= 2 and stc >= 3:',cnt,'| of these without a C5 subgraph:',bad)
check(5); check(6)
