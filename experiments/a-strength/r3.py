from dc import *
import itertools, random
class GSearch(Search):
    def __init__(s,T,N,k,d,b):
        super().__init__(T,N,k); s.d=d; s.b=b
    def run(s):
        r=s.dfs([],frozenset([(s.Q,s.d,s.b)]))
        return r
import dc
_orig=dc.in_filtration
def cover(T,N,d,b,kmax):
    for k in range(kmax+1):
        S=GSearch(T,N,k,d,b)
        # patch final check for requirement b
        dc.in_filtration=lambda Q,P,N,bb=b:_orig(Q,P,N,bb)
        globals()['in_filtration']=dc.in_filtration
        r=S.dfs([],frozenset([(S.Q,d,b)]))
        if r is not None and _orig(T,r,N,b): return k
    return None
def vc(n,edges):
    for k in range(n+1):
        for S in itertools.combinations(range(n),k):
            if all(i in S or j in S for i,j in edges): return k
rng=random.Random(5)
def hide(Q,N):
    while True:
        M=[rng.randrange(1,1<<N) for _ in range(N)]
        if len(rank_basis(M))==N: return transform(Q,M)
res=[]
graphs=[]
for n in (3,4,5):
    allE=list(itertools.combinations(range(n),2))
    for m in range(1,min(len(allE),5)+1):
        cs=list(itertools.combinations(allE,m)); rng.shuffle(cs)
        for E in cs[:6]: graphs.append((n,E))
bad3=bad4=0
for n,E in graphs:
    m=len(E); v=vc(n,E)
    # 3-form T = sum_e a_e x_i x_j ; variables x_0..x_{n-1}, a_e
    T={(1<<i)|(1<<j)|(1<<(n+e)) for e,(i,j) in enumerate(E)}; N3=n+m
    s1=cover(hide(T,N3),N3,3,1,v)
    # 4-form Q = p ^ T
    Q={t|(1<<N3) for t in T}; N4=N3+1
    b2=cover(hide(Q,N4),N4,4,2,v+1)
    if s1!=v: bad3+=1
    if b2!=v+1: bad4+=1
    res.append((n,m,v,s1,b2))
    print(n,E,"VC",v,"slice",s1,"b2(p^T)",b2,flush=True)
print("graphs",len(graphs),"slice!=VC:",bad3,"b2!=VC+1:",bad4)
