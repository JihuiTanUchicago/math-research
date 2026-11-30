import itertools,collections
E5=[(i,(i+1)%5) for i in range(5)]
def stars(cover,assign):
    # returns list of 3 Q's, each a set of (edge index, other endpoint)
    Q={v:set() for v in cover}
    for e,(a,b) in enumerate(E5):
        if a in cover and b in cover: v=assign[(a,b)]
        else: v=a if a in cover else b
        Q[v].add((e,b if v==a else a))
    return [Q[v] for v in cover]
def decomps():
    out=[]
    for cover in itertools.combinations(range(5),3):
        if not all(a in cover or b in cover for a,b in E5): continue
        both=[(a,b) for a,b in E5 if a in cover and b in cover]
        for ch in itertools.product(*[(a,b) for a,b in both]):
            out.append(stars(cover,dict(zip(both,ch))))
    return out
def rank(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def det3(g):
    a=[[g>>(3*i+j)&1 for j in range(3)] for i in range(3)]
    return (a[0][0]*(a[1][1]*a[2][2]^a[1][2]*a[2][1])^a[0][1]*(a[1][0]*a[2][2]^a[1][2]*a[2][0])^a[0][2]*(a[1][0]*a[2][1]^a[1][1]*a[2][0]))&1
GL3=[h for h in range(512) if det3(h)]
D=decomps(); print('star decompositions of C5:',len(D))
best=collections.Counter(); mn=(99,99)
for Q in D:
    for P in D[:2]:          # component 2: up to symmetry two types suffice? use first two as representatives
        for c in GL3:
            om=collections.Counter()
            for k in range(3):
                for l in range(3):
                    if c>>(3*k+l)&1:
                        for (e,w) in Q[k]:
                            for (e2,w2) in P[l]: om[(e,w,e2,w2)]^=1
            T=[t for t,v in om.items() if v]
            r1=collections.defaultdict(int); r2=collections.defaultdict(int)
            for (e,w,e2,w2) in T:
                r1[(e,w2)]^=1<<(w*5+e2); r2[(e,e2)]^=1<<(w*5+w2)
            a,b=rank(list(r1.values())),rank(list(r2.values())); best[(a,b)]+=1
print('distribution of (rank in X1U2|U1X2, rank in X1X2|U1U2):',dict(sorted(best.items())))
