# Round 41: test the pasted "max-rank contraction" lemma.
# Space Fs of n x 2r matrices over F2 with F J G^T symmetric for all F,G.
# Over GF(256): u0 random (max rank), W = im A_u0, K = ker A_u0, N = W cap W^perp.
# Claim: F^T v in N for all F in K, all v.  Also dim Fs <= s + (n-1) eta.
import random, itertools
EXP=[0]*512; LOG=[0]*256; x=1
for i in range(255):
    EXP[i]=x; LOG[x]=i; x<<=1
    if x&256: x^=0x11d
for i in range(255,512): EXP[i]=EXP[i-255]
def mul(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def inv(a): return EXP[255-LOG[a]]
def rref(rows):
    rows=[r[:] for r in rows]; piv=[]; i=0
    m=len(rows[0]) if rows else 0
    for c in range(m):
        p=next((k for k in range(i,len(rows)) if rows[k][c]),None)
        if p is None: continue
        rows[i],rows[p]=rows[p],rows[i]; iv=inv(rows[i][c]); rows[i]=[mul(iv,t) for t in rows[i]]
        for k in range(len(rows)):
            if k!=i and rows[k][c]:
                f=rows[k][c]; rows[k]=[a^mul(f,b) for a,b in zip(rows[k],rows[i])]
        piv.append(c); i+=1
    return rows[:i],piv
def rank(rows): return len(rref(rows)[0]) if rows else 0
def nullspace(rows,m):
    R,piv=rref(rows) if rows else ([],[])
    free=[c for c in range(m) if c not in piv]; out=[]
    for f in free:
        v=[0]*m; v[f]=1
        for r,p in zip(R,piv): v[p]=r[f]
        out.append(v)
    return out
def test(n,r,rng,graph_edges,cover_assign):
    E2=2*r
    def om(a,b): # symplectic form, J=[[0,I],[I,0]]
        t=0
        for i in range(r): t^=mul(a[i],b[i+r])^mul(a[i+r],b[i])
        return t
    # structured start: F_e = u_j (x) e_{B_i}
    Fs=[]
    for (i,j),c in zip(graph_edges,cover_assign):
        o=j if c==i else i
        F=[[0]*E2 for _ in range(n)]; F[o][r+cover_idx[c]]=1; Fs.append(F)
    # extend by random F2 solutions of F J X^T symmetric for all F
    for _ in range(40):
        # unknown X: n*E2 bits ; equations (F J X^T)[p][q] = (F J X^T)[q][p]
        eqs=[]
        for F in Fs:
            FJ=[[F[p][(k+r)%E2] for k in range(E2)] for p in range(n)]
            for p in range(n):
                for q in range(p+1,n):
                    row=[0]*(n*E2)
                    for k in range(E2):
                        row[q*E2+k]^=FJ[p][k]; row[p*E2+k]^=FJ[q][k]
                    eqs.append(row)
        ns=nullspace(eqs,n*E2)
        flat=[sum((F[p] for p in range(n)),[]) for F in Fs]
        cand=[v for v in ns if rank(flat+[v])>len(flat)]
        if not cand: break
        v=[0]*(n*E2)
        for c in cand:
            if rng.random()<0.5: v=[a^b for a,b in zip(v,c)]
        if rank(flat+[v])==len(flat): v=cand[0]
        # need X J X^T symmetric automatically; and pairwise with previous by construction
        Fs.append([v[p*E2:(p+1)*E2] for p in range(n)])
    d=len(Fs)
    u0=[rng.randrange(1,256) for _ in range(n)]
    def A(u,F): return [ _x for _x in [0]*0 ] or [ _dot(u,[F[p][k] for p in range(n)]) for k in range(E2)]
    def _dot(u,col):
        t=0
        for a,b in zip(u,col): t^=mul(a,b)
        return t
    M=[A(u0,F) for F in Fs]            # d x 2r, rows = A_u0(F_i)
    W,_=rref(M); s=len(W)
    # K = left kernel combos
    Mt=[[M[i][k] for i in range(d)] for k in range(E2)]
    K=nullspace(Mt,d)
    # N = W cap W^perp : vectors w=sum c_i W_i with om(w,W_j)=0
    G=[[om(W[i],W[j]) for i in range(s)] for j in range(s)]
    cs=nullspace(G,s) if s else []
    Nb=[[ _dot(c,[W[i][k] for i in range(s)]) for k in range(E2)] for c in cs]; eta=len(Nb)
    ok=True
    for c in K:
        F=[[ _dot(c,[Fs[i][p][k] for i in range(d)]) for k in range(E2)] for p in range(n)]
        for p in range(n):
            if any(F[p]) and rank(Nb+[F[p]])>eta: ok=False
    return d,s,eta,len(K),ok, d<=s+(n-1)*eta
rng=random.Random(5)
bad=0; tot=0
for trial in range(40):
    n=rng.choice([5,6,7]); r=rng.choice([2,3])
    verts=list(range(n)); C=rng.sample(verts,r); cover_idx={c:i for i,c in enumerate(C)}
    edges=[(i,j) for i,j in itertools.combinations(verts,2) if (i in C or j in C) and rng.random()<0.7]
    assign=[i if i in C else j for i,j in edges]
    res=test(n,r,rng,edges,assign); tot+=1
    if not (res[4] and res[5]): bad+=1
    if trial<8: print('n',n,'r',r,'dimF',res[0],'s',res[1],'eta',res[2],'dimK',res[3],'lemma',res[4],'bound',res[5])
print('violations',bad,'/',tot)
