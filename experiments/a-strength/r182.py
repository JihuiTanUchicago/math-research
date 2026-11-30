import itertools,collections,sys
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def subspaces3(nv):
    d=3
    for piv in itertools.combinations(range(nv),d):
        free=[[j for j in range(p+1,nv) if j not in piv] for p in piv]
        for choice in itertools.product(*[range(1<<len(f)) for f in free]):
            rows=[]
            for p,f,c in zip(piv,free,choice):
                r=1<<p
                for t,j in enumerate(f):
                    if c>>t&1: r|=1<<j
                rows.append(r)
            yield rows
def rank(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def nullspace(rows,nu):
    piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    hs=sorted(piv)
    for h in hs:
        for g in hs:
            if g!=h and piv[g]>>h&1: piv[g]^=piv[h]
    out=[]
    for f in range(nu):
        if f in piv: continue
        v=1<<f
        for h in hs:
            if piv[h]>>f&1: v|=1<<h
        out.append(v)
    return out
def det3(g):  # g: 9 bits row-major
    a=[[g>>(3*i+j)&1 for j in range(3)] for i in range(3)]
    return (a[0][0]*(a[1][1]*a[2][2]^a[1][2]*a[2][1])^a[0][1]*(a[1][0]*a[2][2]^a[1][2]*a[2][0])^a[0][2]*(a[1][0]*a[2][1]^a[1][1]*a[2][0]))&1
def analyse(nv,edges,novar=True):
    res=collections.Counter(); good=[]
    for kb in subspaces3(nv):
        S=span(kb)
        if novar and any((1<<v) in S for v in range(nv)): continue
        comp=[]; cur=list(kb)
        for i in range(nv):
            if rank(cur+[1<<i])>rank(cur): cur.append(1<<i); comp.append(1<<i)
        NB=kb+comp       # basis: l1,l2,l3,w1..w_{nv-3}
        if nv-3!=3: return None
        # coordinates of each unit vector in NB
        rows=[(NB[j],1<<j) for j in range(nv)]; piv={}
        for v,c in rows:
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h][0]; c^=piv[h][1]
                else: piv[h]=[v,c]; break
        for h in sorted(piv):
            for g in piv:
                if g!=h and piv[g][0]>>h&1: piv[g][0]^=piv[h][0]; piv[g][1]^=piv[h][1]
        co=[piv[i][1] for i in range(nv)]
        al=[[c>>j&1 for j in range(3)] for c in co]; ga=[[c>>(3+j)&1 for j in range(3)] for c in co]
        cross=lambda a,b:[a[1]&b[2]^a[2]&b[1],a[0]&b[2]^a[2]&b[0],a[0]&b[1]^a[1]&b[0]]
        cs=[cross(ga[v],ga[w]) for v,w in edges]
        if rank([c[0]|c[1]<<1|c[2]<<2 for c in cs])<3: res['r<3']+=1; continue
        eqs=[]
        for (v,w),c in zip(edges,cs):
            row=0
            for j in range(3):
                for k in range(3):
                    if (al[v][j]&ga[w][k])^(al[w][j]&ga[v][k]): row|=1<<(3*j+k)
            for k in range(3):
                if c[k]: row|=1<<(9+k)
            eqs.append(row)
        ns=nullspace(eqs,12); ok=False
        for comb in range(1,1<<len(ns)):
            v=0
            for t,b in enumerate(ns):
                if comb>>t&1: v^=b
            if det3(v&511): ok=True; break
        res['condition N holds' if ok else 'condition N fails']+=1
        if ok: good.append(kb)
    return res,good
G={'prism':[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],'H10':[(0,1),(0,3),(0,4),(0,5),(1,2),(1,4),(1,5),(2,3),(2,5),(3,4)],'h11a':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,5),(3,4)],'h11b':[(0,1),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)],'octa':[(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)],'W5':[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)],'K33':[(i,3+j) for i in range(3) for j in range(3)],'C6':[(i,(i+1)%6) for i in range(6)]}
for name,ed in G.items():
    for nov in (True,False):
        r,good=analyse(6,ed,nov); print('%-6s %s:'%(name,'no vertex var' if nov else 'all K_U     '),dict(r),flush=True)
