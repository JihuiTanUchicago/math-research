# Graph instances of strength modulo an ideal: bounds floor(alpha/2) <= sigma_mod <= minrk_alt/2
# minrk_alt(G) = min rank of an alternating N x N matrix B over F2 with B_ij = 1 for all NON-adjacent i != j (free on edges)
import itertools,time
def rank(M,n):
    M=list(M); r=0
    for c in range(n):
        p=next((i for i in range(r,n) if M[i]>>c&1),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(n):
            if i!=r and M[i]>>c&1: M[i]^=M[r]
        r+=1
    return r
def alpha(n,adj):
    best=0
    for S in range(1<<n):
        vs=[i for i in range(n) if S>>i&1]
        if all(not adj[a]>>b&1 for a,b in itertools.combinations(vs,2)): best=max(best,len(vs))
    return best
def minrk_alt(n,edges):
    pairs=list(itertools.combinations(range(n),2)); E=set(edges); non=[p for p in pairs if p not in E]
    base=[0]*n
    for a,b in non: base[a]|=1<<b; base[b]|=1<<a
    best=n; el=list(E)
    for c in range(1<<len(el)):
        M=list(base)
        for k,(a,b) in enumerate(el):
            if c>>k&1: M[a]|=1<<b; M[b]|=1<<a
        r=rank(M,n)
        if r<best:
            best=r
            if best==0: break
    return best
def info(n,edges):
    adj=[0]*n
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    return alpha(n,adj),minrk_alt(n,edges)
t0=time.time()
for n in range(2,6):
    pairs=list(itertools.combinations(range(n),2)); gaps=0; tot=0; ex=None
    for c in range(1<<len(pairs)):
        edges=[pairs[k] for k in range(len(pairs)) if c>>k&1]
        a,m=info(n,edges); tot+=1
        assert a//2<=m//2
        if a//2<m//2:
            gaps+=1
            if ex is None: ex=(edges,a,m)
    print('N =',n,': labelled graphs',tot,'| with floor(alpha/2) < minrk_alt/2:',gaps,'| first example (edges, alpha, minrk_alt):',ex,'t=%.0f'%(time.time()-t0),flush=True)
def cyc(n): return [(i,(i+1)%n) if i<(i+1)%n else ((i+1)%n,i) for i in range(n)]
def comp(n,edges):
    E=set(edges); return [p for p in itertools.combinations(range(n),2) if p not in E]
for name,n,edges in [('C5',5,cyc(5)),('C6',6,cyc(6)),('C7',7,cyc(7)),('complement of C6',6,comp(6,cyc(6))),('complement of C7',7,comp(7,cyc(7))),('C8',8,cyc(8)),('C9',9,cyc(9))]:
    a,m=info(n,edges); print(name,': alpha',a,'| minrk_alt',m,'| bounds on sigma_mod:',a//2,'<= . <=',m//2,'t=%.0f'%(time.time()-t0),flush=True)
