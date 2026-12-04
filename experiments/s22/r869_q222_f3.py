import itertools, numpy as np, sys, time
p=3; r=3; t0=time.time()
slices=[]
for rr in range(2):
    for ss in range(2):
        T=np.zeros((4,4),dtype=np.int64)
        for G in range(2): T[2*G+rr,2*G+ss]=1
        slices.append(T)
# x index = 2G + r  -> vector space F^2(G) (x) F^2(r)
def kron(h,g): return np.kron(h,g)%p
G1=np.array([[1,1],[0,1]]); G2=np.array([[0,1],[2,0]]); I2=np.eye(2,dtype=np.int64)
gens_right=[kron(G1,I2),kron(G2,I2),kron(I2,G1),kron(I2,G2)]
P01=np.array([[0,1,0],[1,0,0],[0,0,1]]); P12=np.array([[1,0,0],[0,0,1],[0,1,0]]); S0=np.diag([2,1,1])
gens_left=[P01,P12,S0]
def key(B): return tuple(int(v) for v in B.flatten())
seen=set(); reps=[]
for Bt in itertools.product(range(p),repeat=12):
    if Bt in seen: continue
    B=np.array(Bt).reshape(r,4)
    orbit=[Bt]; seen.add(Bt); stack=[B]
    while stack:
        X=stack.pop()
        for g in gens_right:
            Y=(X@g.T)%p; k=key(Y)
            if k not in seen: seen.add(k); stack.append(Y)
        for g in gens_left:
            Y=(g@X)%p; k=key(Y)
            if k not in seen: seen.add(k); stack.append(Y)
    if np.linalg.matrix_rank(B)==3:
        # rank over F_3: compute properly
        reps.append(B)
print('orbit reps', len(reps), round(time.time()-t0), flush=True)
def rank_p(M):
    M=M.copy()%p; m,n=M.shape; rk=0
    for col in range(n):
        piv=[i for i in range(rk,m) if M[i,col]]
        if not piv: continue
        i=piv[0]; M[[rk,i]]=M[[i,rk]]; inv=pow(int(M[rk,col]),p-2,p); M[rk]=(M[rk]*inv)%p
        for j in range(m):
            if j!=rk and M[j,col]: M[j]=(M[j]-M[j,col]*M[rk])%p
        rk+=1
    return rk
reps=[B for B in reps if rank_p(B)==3]
print('rank-3 reps', len(reps), flush=True)
def nullspace(A):
    A=A.copy()%p; m,n=A.shape; piv=[]; row=0
    for col in range(n):
        if row>=m: break
        nz=np.nonzero(A[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]; A[[row,k]]=A[[k,row]]; A[row]=(A[row]*pow(int(A[row,col]),p-2,p))%p
        for rr2 in range(m):
            if rr2!=row and A[rr2,col]: A[rr2]=(A[rr2]-A[rr2,col]*A[row])%p
        piv.append(col); row+=1
    free=[c for c in range(n) if c not in piv]
    N=np.zeros((n,len(free)),dtype=np.int64)
    for k,f in enumerate(free):
        N[f,k]=1
        for rr2,pc in enumerate(piv): N[pc,k]=(-A[rr2,f])%p
    return N
offs=[(i,j) for i in range(r) for j in range(r) if i!=j]; nC=r*4; nvar=nC+len(offs)
us=[u for u in itertools.product(range(p),repeat=4) if any(u) and u[next(i for i in range(4) if u[i])]==1]
def detmod(M):
    return int(round(np.linalg.det(M)))%p
found=0; maxdim=0
for B in reps:
    BT=[(B@T)%p for T in slices]
    for u in us:
        A=np.zeros((4*len(offs),nvar),dtype=np.int64); row=0
        for g in range(4):
            for (i,j) in offs:
                for k in range(4): A[row,j*4+k]+=BT[g][i,k]
                A[row,nC+offs.index((i,j))]-=u[g]; row+=1
        N=nullspace(A); dim=N.shape[1]; maxdim=max(maxdim,dim)
        if dim==0: continue
        idx=np.arange(p**dim); co=np.stack([(idx//p**k)%p for k in range(dim)],axis=1)
        sol=(co@N.T)%p; C=sol[:,:nC].reshape(-1,r,4)
        D=np.zeros((len(sol),4,4),dtype=np.int64)
        for g in range(4):
            Mg=np.einsum('ik,nlk->nil',BT[g],C)%p
            D[:,0,g]=Mg[:,0,0]; D[:,1,g]=Mg[:,1,1]; D[:,2,g]=Mg[:,2,2]; D[:,3,g]=u[g]
        dets=np.rint(np.linalg.det(D.astype(float))).astype(np.int64)%p
        if np.any(dets!=0): found+=1; print('FOUND',B.tolist(),u); sys.exit()
print('done reps',len(reps),'u',len(us),'found',found,'maxdim',maxdim, round(time.time()-t0))
