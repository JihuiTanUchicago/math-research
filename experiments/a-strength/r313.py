# Rank-gap decoding (reconstruction of R005) on a planted instance, t = 1, n = 28 (threshold 16 t^2 + 8 t = 24)
import random,itertools,time
t0=time.time(); rnd=random.Random(313); n=28; t=1
idx=[(i,j) for i in range(n) for j in range(i+1,n)]; pos={p:k for k,p in enumerate(idx)}; N=len(idx)
def rank(q):   # q: set of pair indices
    M=[0]*n
    for k in q:
        i,j=idx[k]; M[i]^=1<<j; M[j]^=1<<i
    r=0
    for c in range(n):
        p=next((i for i in range(r,n) if M[i]>>c&1),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(n):
            if i!=r and M[i]>>c&1: M[i]^=M[r]
        r+=1
    return r
while True:
    A={k for k in range(N) if rnd.random()<0.5}; B={k for k in range(N) if rnd.random()<0.5}
    if min(rank(A),rank(B),rank(A^B))>24: break
print('planted A, B: ranks',rank(A),rank(B),rank(A^B),flush=True)
Q=set()
for a in A:
    ma=(1<<idx[a][0])|(1<<idx[a][1])
    for b in B:
        mb=(1<<idx[b][0])|(1<<idx[b][1])
        if ma&mb==0: Q^={ma|mb}
print('monomials of Q:',len(Q),'t=%.0f'%(time.time()-t0),flush=True)
# all coordinate double contractions
c=[set() for _ in range(N)]
for m in Q:
    v=[i for i in range(n) if m>>i&1]
    for x,y in itertools.combinations(range(4),2):
        rest=[v[z] for z in range(4) if z not in (x,y)]
        c[pos[(v[x],v[y])]]^={pos[(rest[0],rest[1])]}
# step 1: greedy independent set by rank gap
P=[]
for p in range(N):
    if len(P)==2*t: break
    cand=P+[p]; dep=False
    for lam in range(1,1<<len(cand)):
        s=set()
        for k in range(len(cand)):
            if lam>>k&1: s^=c[cand[k]]
        if rank(s)<=4*t*len(cand): dep=True; break
    if not dep: P.append(p)
print('basis pairs',[idx[p] for p in P],'t=%.0f'%(time.time()-t0),flush=True)
# step 2: coordinates
lam_of={}; amb=0
for p in range(N):
    sols=[]
    for lam in range(1<<(2*t)):
        s=set(c[p])
        for k in range(2*t):
            if lam>>k&1: s^=c[P[k]]
        if rank(s)<=4*t*(2*t+1): sols.append(lam)
    if len(sols)!=1: amb+=1
    lam_of[p]=sols[0] if sols else None
print('pairs with a non-unique or missing coordinate vector:',amb,'t=%.0f'%(time.time()-t0),flush=True)
D=[{p for p in range(N) if lam_of[p]>>k&1} for k in range(2*t)]
span_true=[A,B,A^B]
print('D_1, D_2 lie in span(A, B):',[d in span_true for d in D],'| independent:',D[0]!=D[1] and all(D))
# step 3: pairing: Q = g * D_1 D_2 with g in F2 (t = 1)
prod=set()
for a in D[0]:
    ma=(1<<idx[a][0])|(1<<idx[a][1])
    for b in D[1]:
        mb=(1<<idx[b][0])|(1<<idx[b][1])
        if ma&mb==0: prod^={ma|mb}
print('recovered decomposition D_1 * D_2 == Q :',prod==Q,'t=%.0f'%(time.time()-t0))
