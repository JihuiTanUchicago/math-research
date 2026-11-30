# R003 test, s = 1: if A ^ B is in ker mu (A B = 0, A, B independent in Lambda^2 V) then A, B, A + B have rank <= 4 = 4 s q(2s).
import itertools,random,time
def setup(n):
    idx=[(i,j) for i in range(n) for j in range(i+1,n)]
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
    masks=[(1<<i)|(1<<j) for i,j in idx]
    # multiplication table: product of pair-monomials -> quartic monomial index or None
    q4={}
    def prodvec(k):   # for quadric monomial k: list over l of quartic index (or -1)
        out=[]
        for l in range(len(idx)):
            out.append(q4.setdefault(masks[k]|masks[l],len(q4)) if masks[k]&masks[l]==0 else -1)
        return out
    tab=[prodvec(k) for k in range(len(idx))]
    return idx,rank,tab
def annih(A,tab,N):
    # all B with A*B = 0 : nullspace of linear map B -> A*B
    cols=[]
    for l in range(N):
        v=0
        for k in range(N):
            if A>>k&1 and tab[k][l]>=0: v^=1<<tab[k][l]
        cols.append(v)
    basis={}; null=[]
    for i,v in enumerate(cols):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; c^=basis[h][1]
            else: basis[h]=(v,c); break
        else: null.append(c)
    return null
t0=time.time()
n=6; idx,rank,tab=setup(n); N=len(idx); worst=0; pairs=0; viol=0
for A in range(1,1<<N):
    null=annih(A,tab,N)
    if len(null)<=1 and (len(null)==0 or null[0]==A): continue
    rA=rank(A)
    for c in range(1,1<<len(null)):
        B=0
        for k in range(len(null)):
            if c>>k&1: B^=null[k]
        if B==A or B==0: continue
        pairs+=1; m=max(rA,rank(B),rank(A^B)); worst=max(worst,m); viol+=(m>4)
print('n = 6, exhaustive: ordered pairs (A, B), A B = 0, independent:',pairs,'| max rank in span:',worst,'| violations of rank <= 4:',viol,'t=%.0f'%(time.time()-t0),flush=True)
n=8; idx,rank,tab=setup(n); N=len(idx); rnd=random.Random(310); worst=0; pairs=0; viol=0; hist={}
for _ in range(4000):
    r=rnd.random()
    if r<0.5: A=rnd.randrange(1,1<<N)
    else:
        A=0
        for _ in range(rnd.randint(1,4)): A^=1<<rnd.randrange(N)
    null=annih(A,tab,N)
    for c in range(1,min(1<<len(null),64)):
        B=0
        for k in range(len(null)):
            if c>>k&1: B^=null[k]
        if B==A or B==0: continue
        pairs+=1; m=max(rank(A),rank(B),rank(A^B)); worst=max(worst,m); viol+=(m>4); hist[m]=hist.get(m,0)+1
print('n = 8, sampled: pairs',pairs,'| max rank in span:',worst,'| violations:',viol,'| histogram of max rank',sorted(hist.items()),'t=%.0f'%(time.time()-t0))
