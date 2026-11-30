# Level spaces of the permanent at J over F_p: L with perm(J+t) = n! for all t in L (row-centred variant optional).
import numpy as np, itertools, random, time, math, sys
def setup(n,p):
    perms=np.array(list(itertools.permutations(range(n))))
    return perms
def perm_batch(A,perms,p):
    # A: (B,n,n) ints mod p
    n=A.shape[1]; out=np.zeros(A.shape[0],dtype=np.int64)
    for s in perms:
        t=np.ones(A.shape[0],dtype=np.int64)
        for i in range(n): t=(t*A[:,i,s[i]])%p
        out=(out+t)%p
    return out
def grad_batch(A,perms,p):
    # gradient of perm at A: G[i,j] = perm of minor
    B,n,_=A.shape; G=np.zeros((B,n,n),dtype=np.int64)
    for s in perms:
        for i in range(n):
            t=np.ones(B,dtype=np.int64)
            for k in range(n):
                if k!=i: t=(t*A[:,k,s[k]])%p
            G[:,i,s[i]]=(G[:,i,s[i]]+t)%p
    return G
def nullspace(rows,ncol,p):
    M=[list(r) for r in rows]; piv=[]; r=0
    for c in range(ncol):
        pr=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; inv=pow(int(M[r][c]),p-2,p); M[r]=[(x*inv)%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    free=[c for c in range(ncol) if c not in piv]; basis=[]
    for f in free:
        v=[0]*ncol; v[f]=1
        for i,c in enumerate(piv): v[c]=(-M[i][f])%p
        basis.append(v)
    return basis
def grid_points(basis,n,p):
    r=len(basis)
    if r==0: return np.zeros((1,n,n),dtype=np.int64)
    coefs=np.array(list(itertools.product(range(n+1),repeat=r)),dtype=np.int64)
    Bm=np.array(basis,dtype=np.int64).reshape(r,n,n)
    return np.tensordot(coefs,Bm,axes=(1,0))%p
def is_level(basis,n,p,perms,target):
    T=grid_points(basis,n,p); 
    for s in range(0,len(T),20000):
        if not np.all(perm_batch((T[s:s+20000]+1)%p,perms,p)==target): return False
    return True
def extend_candidates(basis,n,p,perms,centred_rows):
    # linear conditions on x: <grad perm(J+t), x> = 0 for t on the grid, plus centring, modulo span(basis)
    T=grid_points(basis,n,p)
    if len(T)>3000: T=T[np.random.choice(len(T),3000,replace=False)]
    G=grad_batch((T+1)%p,perms,p).reshape(len(T),n*n)
    rows=[list(map(int,g)) for g in np.unique(G,axis=0)]
    if centred_rows:
        for i in range(n):
            r=[0]*(n*n)
            for j in range(n): r[i*n+j]=1
            rows.append(r)
    return nullspace(rows,n*n,p)
def search(n,p,centred_rows,restarts,rng,tlimit):
    perms=setup(n,p); target=math.factorial(n)%p; best=0; bestb=None; t0=time.time(); hist={}
    for rs in range(restarts):
        if time.time()-t0>tlimit: break
        basis=[]
        while True:
            S=extend_candidates(basis,n,p,perms,centred_rows)
            # quotient by current span: pick candidates as random combos of S; enumerate if small
            d=len(S)-len(basis)
            if d<=0: break
            Sm=np.array(S,dtype=np.int64)
            tot=p**len(S)
            if tot<=60000:
                coefs=np.array(list(itertools.product(range(p),repeat=len(S))),dtype=np.int64)
            else:
                coefs=np.random.randint(0,p,size=(60000,len(S)))
            X=(coefs@Sm)%p
            order=list(range(len(X))); rng.shuffle(order); found=None; tried=0
            # quick filter: perm(J + x) and perm(J + 2x) = target
            Xm=X.reshape(-1,n,n)
            ok=(perm_batch((Xm+1)%p,perms,p)==target)&(perm_batch((2*Xm+1)%p,perms,p)==target)&(perm_batch((3*Xm+1)%p,perms,p)==target)
            cand=[i for i in order if ok[i] and X[i].any()]
            for i in cand[:400]:
                x=list(map(int,X[i]))
                # independent of basis?
                if len(nullspace(basis+[x],n*n,p))!=n*n-len(basis)-1: continue
                if is_level(basis+[x],n,p,perms,target): found=x; break
            if found is None: break
            basis.append(found)
        hist[len(basis)]=hist.get(len(basis),0)+1
        if len(basis)>best: best=len(basis); bestb=[b[:] for b in basis]
    return best,hist,time.time()-t0
if __name__=="__main__":
    rng=random.Random(26); np.random.seed(26)
    for n,p,centred,restarts,tl in [(2,7,False,30,20),(3,7,False,40,60),(3,7,True,40,40),(4,7,True,25,170),(5,7,True,6,200)]:
        best,hist,dt=search(n,p,centred,restarts,rng,tl)
        print("n",n,"p",p,"row-centred" if centred else "general","largest level space found",best,"(2n-3 =",2*n-3,") maximal-chain lengths",dict(sorted(hist.items())),"%.0fs"%dt,flush=True)
