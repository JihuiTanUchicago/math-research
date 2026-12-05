import numpy as np, itertools, random, sys, time
# Tensors over F_p as int arrays shape (r,r,r). Check <t> <= B by search over x,y tuples, z solved by enumeration.
def vecs(p,n): return np.array(list(itertools.product(range(p),repeat=n)),dtype=np.int64)
def rank_mod(M,p):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=[i for i in range(r,rows) if M[i,c]%p]
        if not piv: continue
        i=piv[0]; M[[r,i]]=M[[i,r]]; inv=pow(int(M[r,c]),p-2,p); M[r]=(M[r]*inv)%p
        for j in range(rows):
            if j!=r and M[j,c]: M[j]=(M[j]-M[j,c]*M[r])%p
        r+=1
    return r
def ge(B,t,p):
    r=B.shape[0]
    if t<=0: return True
    V=vecs(p,r)[1:]
    # independent t-tuples
    tups=[tp for tp in itertools.product(range(len(V)),repeat=t) if rank_mod(V[list(tp)],p)==t]
    Z=vecs(p,r)
    delta=np.zeros((t,t,t),dtype=np.int64)
    for a in range(t): delta[a,a,a]=1
    Yt=np.array(tups)
    for xt in tups:
        if list(xt)!=sorted(xt): continue
        X=V[list(xt)]                      # t x r
        Mx=np.einsum('ai,ijk->ajk',X,B)%p  # t x r x r
        Ys=V[Yt]                           # N x t x r
        W=np.einsum('ajk,nbj->nabk',Mx,Ys)%p   # N x t x t x r
        D=np.einsum('nabk,zk->nabz',W,Z)%p     # N x t x t x |Z|
        ok=np.ones(len(Yt),dtype=bool)
        for c in range(t):
            match=np.all(D==delta[:,:,c][None,:,:,None],axis=(1,2)).any(axis=1)
            ok&=match
        if ok.any(): return True
    return False
def Q(B,p,start=None):
    r=B.shape[0]; t=0
    while t<r and ge(B,t+1,p): t+=1
    return t
def rand_C(r,s,p):
    C=np.zeros((r,r,r),dtype=np.int64)
    for _ in range(s):
        leg=random.randrange(3); a=np.random.randint(0,p,r); M=np.random.randint(0,p,(r,r))
        T=np.einsum('i,jk->ijk',a,M)
        C+=np.moveaxis(T,0,leg)
    return C%p
def unit(r):
    U=np.zeros((r,r,r),dtype=np.int64)
    for k in range(r): U[k,k,k]=1
    return U
random.seed(1); np.random.seed(1)
t0=time.time(); viol=0; n=0; tight=0
for p,r,s,N in [(2,3,1,150),(2,3,2,150),(3,3,1,40),(3,3,2,40),(2,4,1,15),(2,4,2,40),(2,4,3,40),(3,4,3,10)]:
    for _ in range(N):
        C=rand_C(r,s,p); B=(unit(r)-C)%p
        need=r-s
        ok=ge(B,need,p); n+=1
        if not ok: viol+=1; print("VIOLATION",p,r,s,B.tolist(),C.tolist())
        elif p==2 and r==3 and need<r and not ge(B,need+1,p): tight+=1
    print(p,r,s,"done",round(time.time()-t0,1),flush=True)
print("cases",n,"violations",viol,"tight (Q(B)=r-s exactly)",tight)
