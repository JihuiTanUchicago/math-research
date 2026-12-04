# Independent check: Q_F2(<2,2,2>) >= 3 ? via R186 uniform form. Slices T_g, g = (r,s) output coords of M(x,y)=x0 y0^T+x1 y1^T.
import itertools, numpy as np
p=2; r=3
# x index: (G, r) -> 2G+r ; y index (G,s) -> 2G+s
slices=[]
for rr in range(2):
    for ss in range(2):
        T=np.zeros((4,4),dtype=np.int64)
        for G in range(2): T[2*G+rr,2*G+ss]=1
        slices.append(T)
def nullspace(A):
    A=A.copy()%p; m,n=A.shape; piv=[]; row=0
    for col in range(n):
        if row>=m: break
        nz=np.nonzero(A[row:,col])[0]
        if len(nz)==0: continue
        k=row+nz[0]; A[[row,k]]=A[[k,row]]
        for rr2 in range(m):
            if rr2!=row and A[rr2,col]: A[rr2]=(A[rr2]-A[rr2,col]*A[row])%p
        piv.append(col); row+=1
    free=[c for c in range(n) if c not in piv]
    N=np.zeros((n,len(free)),dtype=np.int64)
    for k,f in enumerate(free):
        N[f,k]=1
        for rr2,pc in enumerate(piv): N[pc,k]=(-A[rr2,f])%p
    return N
offs=[(i,j) for i in range(r) for j in range(r) if i!=j]
nC=r*4; nvar=nC+len(offs)
def det4(M):
    return int(round(np.linalg.det(M)))%p
found=0; checked=0
for Bt in itertools.product(range(2),repeat=12):
    B=np.array(Bt).reshape(r,4)
    if np.linalg.matrix_rank(B)<3: continue  # B must have rank 3 (else image can't contain <3>)
    for u in itertools.product(range(2),repeat=4):
        if not any(u): continue
        # unknowns C (r x 4) entries c[j,k] index j*4+k, X offdiag
        A=np.zeros((4*len(offs),nvar),dtype=np.int64); row=0
        for g,T in enumerate(slices):
            BT=(B@T)%p   # r x 4
            for (i,j) in offs:
                # (B T C^T)[i,j] = sum_k BT[i,k] C[j,k]
                for k in range(4): A[row,j*4+k]+=BT[i,k]
                A[row,nC+offs.index((i,j))]-=u[g]; row+=1
        N=nullspace(A); dim=N.shape[1]; checked+=1
        for co in itertools.product(range(2),repeat=dim):
            sol=(N@np.array(co))%p if dim else np.zeros(nvar,dtype=np.int64)
            C=sol[:nC].reshape(r,4)
            D=np.zeros((4,4),dtype=np.int64)
            for g,T in enumerate(slices):
                Mg=(B@T@C.T)%p
                D[:3,g]=np.diag(Mg); D[3,g]=u[g]
            if det4(D)!=0:
                found+=1; print('FOUND', B.tolist(), u, C.tolist()); raise SystemExit
print('checked (B,u) pairs', checked, 'found', found)
