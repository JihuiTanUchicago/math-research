import itertools, json, time
n=7; tri=[sum(1<<i for i in c) for c in itertools.combinations(range(n),3)]; idx={m:k for k,m in enumerate(tri)}
GL=1
for i in range(7): GL*=(2**7-2**i)
# transvection x_i -> x_i + x_j acting on monomials: monomial m containing i and not j maps to m + (m with i replaced by j)
def gens():
    G=[]
    for i in range(n):
        for j in range(n):
            if i==j: continue
            tab=[0]*35
            for k,m in enumerate(tri):
                img=1<<k
                if (m>>i)&1 and not (m>>j)&1: img|=1<<idx[m^(1<<i)^(1<<j)]
                tab[k]=img
            G.append(tab)
    return G
G=gens()
def act(tab,w):
    out=0; k=0
    while w:
        if w&1: out^=tab[k]
        w>>=1; k+=1
    return out
def orbit(w0,cap=5_000_000):
    seen={w0}; front=[w0]
    while front:
        nxt=[]
        for w in front:
            for tab in G:
                x=act(tab,w)
                if x not in seen: seen.add(x); nxt.append(x)
        front=nxt
        if len(seen)>cap: return None
    return len(seen)
t0=time.time()
for name,w in (('123 (decomposable)',[7]),('137+247+567  bin (0,63,0,64)',[sum(1<<(i-1) for i in t) for t in ((1,3,7),(2,4,7),(5,6,7))])):
    w0=sum(1<<idx[m] for m in w); o=orbit(w0); print(name,'orbit size',o,'divides |GL7|:',GL%o==0,'%.0fs'%(time.time()-t0),flush=True)
