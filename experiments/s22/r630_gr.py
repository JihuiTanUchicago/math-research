# Geometric rank estimate for the F053 supports via exact point counts over F_p:
# |V(F_p)| = sum_x p^{n_b - rank_p M(x)}, M(x)[c][b] = sum_{a:(a,b,c) in H} x_a.
# For large p, |V| ~ (#top components) p^{dim V}; GR = n_a + n_b - dim V.
import random, itertools, numpy as np, sys, math
exec(open('r629_gap.py').read().split('cnt={}')[0])
def batch_rank(Ms,p):
    Ms=Ms.copy()%p; N,R,C=Ms.shape; rank=np.zeros(N,dtype=int)
    for col in range(C):
        rows=np.arange(R)[None,:]
        cand=(Ms[:,:,col]!=0)&(rows>=rank[:,None])
        has=cand.any(1); piv=np.argmax(cand,1)
        idx=np.where(has)[0]
        if len(idx)==0: continue
        r=rank[idx]; pr=piv[idx]
        tmp=Ms[idx,r,:].copy(); Ms[idx,r,:]=Ms[idx,pr,:]; Ms[idx,pr,:]=tmp
        pv=Ms[idx,r,col]; inv=np.array([pow(int(v),p-2,p) for v in range(p)])[pv]
        Ms[idx,r,:]=(Ms[idx,r,:]*inv[:,None])%p
        f=Ms[idx,:,col].copy(); f[np.arange(len(idx)),r]=0
        Ms[idx]=(Ms[idx]-f[:,:,None]*Ms[idx,r,:][:,None,:])%p
        rank[idx]+=1
    return rank
def count(H,dims,p):
    na,nb,nc=dims
    X=np.array(list(itertools.product(range(p),repeat=na)),dtype=np.int64)
    Ms=np.zeros((len(X),nc,nb),dtype=np.int64)
    for (a,b,c) in H: Ms[:,c,b]+=X[:,a]
    rk=batch_rank(Ms,p)
    return sum(p**(nb-int(r)) for r in rk), na+nb
cases=[]
for seed,n,tr in [(1,4,40),(2,5,25),(11,5,66),(12,4,111)]:
    rng=random.Random(seed)
    for t in range(tr):
        A=sorted(rng.sample(range(3*n),n)); B=sorted(rng.sample(range(3*n),n)); K=rng.randrange(2*n,6*n)
        Cv=sorted({K-a-b for a in A for b in B if 0<=K-a-b<3*n})
        if len(Cv)>n: Cv=sorted(rng.sample(Cv,n))
        H=[(A.index(a),B.index(b),Cv.index(K-a-b)) for a in A for b in B if (K-a-b) in Cv]
        H=[e for e in H if rng.random()<0.7]
        if len(H)<2: continue
        vi,v,tt=nuind(H),nu3(H),tau3(H)
        if vi<v==tt: cases.append((H,[n,n,max(1,len(Cv))],vi,v,tt))
part=int(sys.argv[1]); tot=int(sys.argv[2])
for i,(H,dims,vi,v,tt) in enumerate(cases):
    if i%tot!=part: continue
    out=[]
    for p in (7,11,13):
        cnt,N=count(H,dims,p); out.append(N-math.log(cnt,p))
    print(f"case {i} nu_ind={vi} nu=tau={v} GR-estimates p=7,11,13: "+" ".join(f"{x:.3f}" for x in out)+f"  H={H}",flush=True)
