import itertools,random,collections,time,sys
n=9; rng=random.Random(133); t0=time.time()
allq=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(n),2)]; NQ=len(allq)
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def arank(A):
    M=[0]*n
    for q in A:
        i,j=[b for b in range(n) if q>>b&1]; M[i]^=1<<j; M[j]^=1<<i
    return rk(M)
def cols(A,off):  # for each unknown u: quartic image as dict monomial->bitmask of unknowns
    rows=collections.defaultdict(int)
    for u,q in enumerate(allq):
        for m in pm(A,{q}): rows[m]^=1<<(off+u)
    return rows
def nullity(rowsets):
    rows=[]
    for r in rowsets: rows+=list(r.values())
    return 2*NQ-rk(rows)
def joint(A1,A2):
    r1=cols(A1,0); r2=cols(A2,NQ); comb=collections.defaultdict(int)
    for m,v in r1.items(): comb[m]^=v
    for m,v in r2.items(): comb[m]^=v
    N=nullity([comb]); N0=nullity([r1,r2]); return N,N0,N-N0-(1 if pm(A1,A2) else 0)
def lf(): return {1<<j for j in range(n) if rng.random()<0.5} or {1}
tab=collections.defaultdict(collections.Counter); ex={}
while time.time()-t0<200:
    k1,k2=rng.randint(1,4),rng.randint(1,4); sh=rng.randint(0,min(k1,k2)*2)
    F1=[lf() for _ in range(2*k1)]; F2=[lf() for _ in range(2*k2)]
    pos=rng.sample(range(2*k2),min(sh,2*k2))
    for p in pos: F2[p]=rng.choice(F1)
    A1=set(); A2=set()
    for i in range(k1): A1^=pm(F1[2*i],F1[2*i+1])
    for i in range(k2): A2^=pm(F2[2*i],F2[2*i+1])
    if not A1 or not A2 or A1==A2: continue
    N,N0,e=joint(A1,A2); key=tuple(sorted((arank(A1),arank(A2))))+(arank(A1^A2),)
    tab[key][e]+=1
    if e>0 and key not in ex: ex[key]=(sorted(A1),sorted(A2),N,N0)
print('n=9. type (rank A1, rank A2, rank A1+A2): excess distribution   [excess = nullity - dim(Ann(A1) x Ann(A2)) - [A1A2 != 0]]')
for k in sorted(tab): print(k,dict(sorted(tab[k].items())))
