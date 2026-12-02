# Disjoint case of the star lemma: do the one-hyperplane constructions always work for SOME choice?
# Construction X(f, idx): hyperplane killing vector (u for a, u' for b, w' for c) through idx in coordinate f,
# plain projection dropping idx in the other two coordinates; check Q(R') >= r-1 over F2 by SAT.
import random, itertools, sys, numpy as np
exec(open('r647_star.py').read().split('p=int(sys.argv[1])')[0])
p=2
def full(r,vecs):
    u,v,up,vp,w,wp=[np.array(x) for x in vecs]
    T=np.zeros((r,r,r),dtype=int)
    for i in range(r): T[i,i,i]=1
    T-=np.einsum('i,j,k->ijk',u,up,w)+np.einsum('i,j,k->ijk',u,vp,wp)+np.einsum('i,j,k->ijk',v,up,wp)
    return T%p
def construct(T,r,f,idx,kill):
    # functionals: coordinate f uses e_l - kill_l/kill_idx e_idx (mod 2: kill_idx = 1), others plain, l != idx
    M=[]
    for g in range(3):
        rows=[]
        for l in range(r):
            if l==idx: continue
            row=np.zeros(r,dtype=int); row[l]=1
            if g==f: row[idx]=(-kill[l])%p
            rows.append(row)
        M.append(np.array(rows))
    R=np.einsum('ia,jb,kc,abc->ijk',M[0],M[1],M[2],T)%p
    return R
def Qge_arr(R,q):
    m=R.shape[0]; cells=[]
    for idx in itertools.product(range(m),repeat=3):
        cells+=[idx]*int(R[idx])
    return Qge_sat([m,m,m],cells,q,p)
r=int(sys.argv[1]); N=int(sys.argv[2]); rng=random.Random(648+r); stats={}
for t in range(N):
    perm=list(range(r)); rng.shuffle(perm)
    # disjoint supports I, J, K
    sizes=[1,1,1]
    for _ in range(rng.randint(0,r-3)): sizes[rng.randrange(3)]+=1
    I=perm[:sizes[0]]; J=perm[sizes[0]:sizes[0]+sizes[1]]; K=perm[sizes[0]+sizes[1]:sum(sizes)]
    vec=lambda S:[1 if i in S else 0 for i in range(r)]
    u,up,wp=vec(I),vec(J),vec(K)
    v,vp,w=[[rng.randrange(2) for _ in range(r)] for _ in range(3)]
    T=full(r,[u,v,up,vp,w,wp])
    whole=Qge_arr(T,r-1)
    works=[]
    for f,kill,S in ((0,u,I),(1,up,J),(2,wp,K)):
        for idx in S:
            if Qge_arr(construct(T,r,f,idx,kill),r-1): works.append((f,idx))
    key=(whole, len(works)>0); stats[key]=stats.get(key,0)+1
    if whole and not works: print("no construction works:",dict(I=I,J=J,K=K,v=v,vp=vp,w=w),flush=True)
print(f"r={r}: (Q>=r-1, some construction works):",stats)
