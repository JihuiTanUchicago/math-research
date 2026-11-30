import itertools,collections
V=6; E=list(itertools.combinations(range(V),2)); ne=len(E); eid={e:i for i,e in enumerate(E)}
star=[sum(1<<i for i,e in enumerate(E) if v in e) for v in range(V)]
tris=[sum(1<<eid[p] for p in itertools.combinations(t,2)) for t in itertools.combinations(range(V),3)]
covers=[]
for k in range(4):
    for S in itertools.combinations(range(V),k): covers.append((k,__import__('functools').reduce(lambda a,b:a|b,[star[v] for v in S],0)))
covers=[(k,c) for k,c in covers]
def stc_le3(g):
    tp=[t for t in tris if t&~g==0]
    for k,c in covers:
        rem=g&~c
        if not rem: return True
        r=3-k
        if r==0 or bin(rem).count('1')>3*r: continue
        for i,t in enumerate(tp):
            r1=rem&~t
            if not r1: return True
            if r<2: continue
            for j in range(i+1,len(tp)):
                r2=r1&~tp[j]
                if not r2: return True
                if r<3: continue
                for l in range(j+1,len(tp)):
                    if not r2&~tp[l]: return True
    return False
def copies(edges):
    out=set()
    for p in itertools.permutations(range(V)):
        out.add(sum(1<<eid[tuple(sorted((p[a],p[b])))] for a,b in edges))
    return list(out)
W5=copies([(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)]); PR=copies([(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)])
print('labelled copies: W5',len(W5),'prism',len(PR))
def canon_inv(g):
    es=[E[i] for i in range(ne) if g>>i&1]; deg=collections.Counter(v for e in es for v in e)
    return (len(es),tuple(sorted(deg[v] for v in range(V))),tuple(sorted(tuple(sorted((deg[a],deg[b]))) for a,b in es)),sum(1 for t in tris if t&~g==0))
cls=collections.defaultdict(list)
for g in range(1,1<<ne):
    if stc_le3(g): continue
    hasW=any(c&~g==0 for c in W5); hasP=any(c&~g==0 for c in PR)
    cls[(hasW,hasP,canon_inv(g))].append(g)
tab=collections.Counter((k[0],k[1]) for k in cls)
print('6-vertex graphs with stc >= 4, invariant classes by (contains W5, contains prism):',dict(tab))
for k in sorted(cls,key=lambda k:(k[0],k[2][0])):
    if not k[0]:
        g=cls[k][0]; print('  no W5: edges',k[2][0],'degrees',k[2][1],'triangles',k[2][3],'labelled',len(cls[k]),'example',[E[i] for i in range(ne) if g>>i&1])
