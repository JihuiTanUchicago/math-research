# Test of R002 over F2: every affine subspace {beta : <beta, A_i> = c_i, i <= d} of alternating forms contains an element
# of rank <= 2 q(d), q(d) = max{r : r(r+1)/2 <= d}.  Forms are bit vectors over the pairs (i<j); <beta, A> = parity(beta & A).
import itertools,random,sys,time
def q(d):
    r=0
    while (r+1)*(r+2)//2<=d: r+=1
    return r
def setup(n):
    idx=[(i,j) for i in range(n) for j in range(i+1,n)]; pos={p:k for k,p in enumerate(idx)}
    def rank(b):
        M=[0]*n
        for k,(i,j) in enumerate(idx):
            if b>>k&1: M[i]|=1<<j; M[j]|=1<<i
        r=0
        for c in range(n):
            p=next((i for i in range(r,n) if M[i]>>c&1),None)
            if p is None: continue
            M[r],M[p]=M[p],M[r]
            for i in range(n):
                if i!=r and M[i]>>c&1: M[i]^=M[r]
            r+=1
        return r
    return idx,rank
par=lambda x:bin(x).count('1')&1
t0=time.time(); rnd=random.Random(309)
n=6; idx,rank=setup(n); N=len(idx)
byrank={0:[],2:[],4:[],6:[]}
for b in range(1<<N): byrank[rank(b)].append(b)
print('n = 6: forms by rank',{k:len(v) for k,v in byrank.items()},'t=%.0f'%(time.time()-t0),flush=True)
low={1:byrank[0]+byrank[2],2:byrank[0]+byrank[2]+byrank[4]}
def check(As,L):
    d=len(As); seen=set()
    for b in L:
        s=0
        for k,A in enumerate(As): s|=par(b&A)<<k
        seen.add(s)
        if len(seen)==1<<d: return None
    return [s for s in range(1<<d) if s not in seen]
# d = 2, exhaustive up to GL6 on the first form: reps of rank 2, 4, 6
reps=[byrank[2][0],byrank[4][0],byrank[6][0]]; bad=[]; cnt=0
for A1 in reps:
    for A2 in range(1,1<<N):
        if A2==A1: continue
        cnt+=1; m=check([A1,A2],low[1])
        if m: bad.append((A1,A2,m))
print('n = 6, d = 2 (rank <= 2 required), all pairs with first form a GL-representative:',cnt,'| failures',len(bad),bad[:3],'t=%.0f'%(time.time()-t0),flush=True)
def indep(As):
    b={}
    for v in As:
        while v:
            h=v.bit_length()-1
            if h in b: v^=b[h]
            else: b[h]=v; break
        else: return False
    return True
for d,trials in ((3,20000),(4,10000),(5,5000)):
    bad=[]; cnt=0
    for _ in range(trials):
        As=[rnd.randrange(1,1<<N) for _ in range(d)]
        if not indep(As): continue
        cnt+=1; m=check(As,low[q(d)])
        if m: bad.append((As,m))
    print('n = 6, d =',d,'(rank <=',2*q(d),'required), random W:',cnt,'| failures',len(bad),bad[:2],'t=%.0f'%(time.time()-t0),flush=True)
