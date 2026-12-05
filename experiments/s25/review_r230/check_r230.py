# Independent referee check of R230: T_m = sum e_a x e_b x e_{a+b mod m} over F_p, m even, m | p-1.
import itertools
def prim_root(m,p):
    for w in range(2,p):
        if pow(w,m,p)==1 and all(pow(w,m//q,p)!=1 for q in range(2,m+1) if m%q==0 and all(q%r for r in range(2,q))):
            return w
def dft_diag(m,p):
    # (A x A x C) T with A[i,a]=w^{ia}, C[k,c]=w^{-kc}; expect m^2 * unit tensor <m>
    w=prim_root(m,p); assert w
    out={}
    for a in range(m):
        for b in range(m):
            c=(a+b)%m
            for i in range(m):
                for j in range(m):
                    for k in range(m):
                        v=pow(w,(i*a+j*b-k*c)%m,p)
                        out[(i,j,k)]=(out.get((i,j,k),0)+v)%p
    exp={(k,k,k):(m*m)%p for k in range(m)}
    nz={key:v for key,v in out.items() if v}
    return nz==exp and (m*m)%p!=0
def nu(m):
    # max number of cells (a,b,a+b) pairwise distinct in all 3 coords: max partial transversal
    best=0
    # full transversal test via permutations; partial via m-1 subsets
    for s in itertools.permutations(range(m)):
        if len({(a+s[a])%m for a in range(m)})==m: return m
    # size m-1: choose omitted row r and injection
    for r in range(m):
        rows=[a for a in range(m) if a!=r]
        for s in itertools.permutations(range(m),m-1):
            if len({(a+b)%m for a,b in zip(rows,s)})==m-1: return m-1
    return None
def nup(m,p,f):
    # cells pairwise distinct in the two coords != f, coord-f value used <= p-1 times
    for s in itertools.permutations(range(m)):
        cells=[(a,s[a],(a+s[a])%m) for a in range(m)]  # distinct in coords 0,1
        # re-coordinatize so that the two "distinct" coords are the ones != f
        if f==2: cs=cells
        elif f==0: cs=[((c-b)%m,b,c) for (b,c) in [(x[0],x[1]) for x in cells]]  # b,c distinct
        else: cs=[(a,(c-a)%m,c) for (a,c) in [(x[0],x[1]) for x in cells]]       # a,c distinct
        o=[x for x in range(3) if x!=f]
        assert len({x[o[0]] for x in cs})==m and len({x[o[1]] for x in cs})==m
        if max([sum(1 for x in cs if x[f]==v) for v in range(m)])<=p-1: return m
    return None
for (p,m) in [(3,2),(5,2),(5,4),(7,2),(7,6),(13,4),(13,6),(17,8),(11,10) if False else (31,6)]:
    assert (p-1)%m==0 and m%2==0
    print(p,m,"DFT->m^2<m>:",dft_diag(m,p),"nu:",nu(m),"nu^(p)_f:",[nup(m,p,f) for f in range(3)])
for m in [3,5,7]:
    print("odd m",m,"nu:",nu(m))
