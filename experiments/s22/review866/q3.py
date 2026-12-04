import itertools, sys
def rank(rows,p):
    M=[list(r) for r in rows]; r=0
    if not M: return 0
    n=len(M[0])
    for c in range(n):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]%p: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow(M[r][c],p-2,p)
        M[r]=[v*inv%p for v in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
def nullspace(M,p,n):
    # M list of rows length n; return basis of {z: Mz=0}
    A=[list(r) for r in M]; piv=[]; r=0
    for c in range(n):
        pr=None
        for i in range(r,len(A)):
            if A[i][c]%p: pr=i;break
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]; inv=pow(A[r][c],p-2,p); A[r]=[v*inv%p for v in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]%p:
                f=A[i][c]; A[i]=[(a-f*b)%p for a,b in zip(A[i],A[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; basis=[]
    for f in free:
        z=[0]*n; z[f]=1
        for k,c in enumerate(piv): z[c]=(-A[k][f])%p
        basis.append(z)
    return basis
def projpoints(n,p):
    pts=[]
    for v in itertools.product(range(p),repeat=n):
        nz=[x for x in v if x]
        if nz and next(x for x in v if x)==1: pts.append(v)
    return pts
def Q3(T,p,Ks=None,dim=4):
    # T[a][b][c]; does T restrict to <3>?
    if Ks is None: Ks=projpoints(dim,p)
    xs=projpoints(dim,p)
    for K in Ks:
        # projection P with kernel K: rows = basis of annihilator... we need P: F^4->F^3 with ker = span K.
        # P rows = basis of {phi : phi.K=0}
        P=nullspace([list(K)],p,dim)
        # L_x : z -> P T(x,z): 3x4 matrix
        L={}
        for x in xs:
            Tx=[[sum(x[a]*T[a][b][c] for a in range(dim))%p for c in range(dim)] for b in range(dim)] # Tx[b][c]
            L[x]=[[sum(P[k][c]*Tx[b][c] for c in range(dim))%p for b in range(dim)] for k in range(3)]
        N={}
        def nul(a,b):
            key=(a,b) if a<=b else (b,a)
            if key not in N: N[key]=nullspace(L[a]+L[b],p,dim)
            return N[key]
        for tri in itertools.combinations_with_replacement(xs,3):
            V=[]
            ok=True
            for j in range(3):
                o=[tri[i] for i in range(3) if i!=j]
                W=nul(o[0],o[1])
                img=[[sum(L[tri[j]][k][b]*w[b] for b in range(dim))%p for k in range(3)] for w in W]
                if rank(img,p)==0: ok=False;break
                V.append(img)
            if not ok: continue
            if all(rank(V[a]+V[b],p)>=2 for a,b in [(0,1),(0,2),(1,2)]) and rank(V[0]+V[1]+V[2],p)==3:
                return (K,tri)
    return None
def mm222():
    # sum e_ij (x) e_jk (x) e_ki ; index ij -> 2i+j
    T=[[[0]*4 for _ in range(4)] for _ in range(4)]
    for i,j,k in itertools.product(range(2),repeat=3):
        T[2*i+j][2*j+k][2*k+i]=1
    return T
def Mtensor():
    T=[[[0]*4 for _ in range(4)] for _ in range(4)]
    for G,r,s in itertools.product(range(2),repeat=3):
        T[2*G+r][2*G+s][2*r+s]=1
    return T
def segre_pol():
    T=[[[0]*4 for _ in range(4)] for _ in range(4)]
    for r,s in itertools.product(range(2),repeat=2):
        T[r][2+s][2*r+s]+=1   # a_r c_s
        T[2+s][r][2*r+s]+=1   # b_s d_r  (x=(a,b): b index 2+s; z=(d,c): d index r)
    return T
def unit3():
    T=[[[0]*4 for _ in range(4)] for _ in range(4)]
    for i in range(3): T[i][i][i]=1
    return T
if __name__=="__main__":
    p=int(sys.argv[1]); which=sys.argv[2]; norm=len(sys.argv)>3
    T={'mm':mm222,'M':Mtensor,'seg':segre_pol,'unit':unit3}[which]()
    Ks=None
    if norm:
        Ks=[(1,0,0,1),(1,0,0,0)]  # I and E11 in coordinates (r,s)->2r+s
    print(p,which,'norm' if norm else 'full', Q3(T,p,Ks))
