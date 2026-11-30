# r400.py (round 387): graph criterion for one product with P' = m0, P = m1 + m2 (section 41).
# Vertices: cubic orbit classes. Edges: {[t m1], [t m2]} for every variable t outside m1 and m2.
# Grounded: [t m0] (t not in m0), [t m2] (t in m1), [t m1] (t in m2).
# Row a is covered iff c_a is grounded or its component contains a grounded vertex. Compared with r398's linear algebra.
import sys,time
exec(open('r398.py').read().split("hist={}; t0=time.time(); best=(0,None)")[0])
def graph_rows(m0,m1,m2):
    parent={}
    def find(x):
        while parent.setdefault(x,x)!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    ground=set()
    for t in range(n):
        if t not in m0: ground.add(canon((t,)+m0))
        a=None if t in m1 else canon((t,)+m1); b=None if t in m2 else canon((t,)+m2)
        if a is not None and b is not None:
            ra,rb=find(a),find(b)
            if ra!=rb: parent[ra]=rb
        elif a is not None: ground.add(a)
        elif b is not None: ground.add(b)
    groots={find(gv) for gv in ground}
    rows=[]
    for a in range(p):
        c=canon((0,p+a,2*p+a))
        if find(c) in groots: rows.append(a)
    return rows
def la_rows(m0,m1,m2):
    gs=[]
    for t in range(n):
        v=0
        if t not in m1: v^=1<<oid((t,)+m1)
        if t not in m2: v^=1<<oid((t,)+m2)
        if v: gs.append(v)
    B=basis_of(basis_of(G1[m0])+gs)
    return [a for a in range(p) if red(B,Trow[a])==0]
bad=0; cnt=0; hist={}
for m0 in reps:
    for i,m1 in enumerate(cross):
        if m1==m0: continue
        for m2 in cross[i+1:]:
            if m2==m0: continue
            k1=None if set(m1)&set(m0) else canon(m1+m0); k2=None if set(m2)&set(m0) else canon(m2+m0)
            if (k1 is None)!=(k2 is None) or (k1 is not None and k1!=k2): continue
            g=graph_rows(m0,m1,m2); l=la_rows(m0,m1,m2); cnt+=1
            if g!=l: bad+=1
            hist[len(g)]=hist.get(len(g),0)+1
print('p',p,'lambda',lam,'configurations',cnt,'graph criterion disagrees with linear algebra in',bad,'| rows histogram',dict(sorted(hist.items())),flush=True)
