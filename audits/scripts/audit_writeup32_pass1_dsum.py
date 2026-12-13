# Second AI audit, run 211: independent test of 32.4 (R810) of
# proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: corank N(B1 + B2) = corank N1 + corank N2
# and the directed cycles of a direct sum are those of the summands; also the
# structural statements of 32.1 (R_2 meets span(C) only in C and 0; at most one
# arc from C into a node; no arc back) and 32.2 (corank N = number of cycles in
# these samples).  Written from the definitions of 33.1 only.
# R_2 = NONZERO x with rank M_x <= 2.  Usage: python3 audit_writeup32_pass1_dsum.py
import random, itertools, sys
random.seed(211)
def mk(d, t):               # t: dict (i,j)->value, i<j
    B=[[0]*d for _ in range(d)]
    for i in range(d): B[i][i]=1<<i
    for (i,j),v in t.items(): B[i][j]=B[j][i]=v
    return B
def analyse(d,B):
    NP=1<<d
    Mx=[[0]*d for _ in range(NP)]
    for x in range(NP):
        for j in range(d):
            r=0
            for i in range(d):
                if x>>i&1: r^=B[i][j]
            Mx[x][j]=r
    def rk(vs):
        b=[]
        for v in vs:
            for w in b: v=min(v,v^w)
            if v: b.append(v)
        return len(b)
    def Bf(x,y):
        r=0
        for j in range(d):
            if y>>j&1: r^=Mx[x][j]
        return r
    R=[x for x in range(1,NP) if rk(Mx[x])<=2]
    idx={x:i for i,x in enumerate(R)}
    rows=[]; adj={x:[] for x in R}
    for x in R:
        m=0
        for y in R:
            if Bf(x,y)==x:
                m|=1<<idx[y]
                if y!=x: adj[x].append(y)
        rows.append(m)
    corank=len(R)-rk(rows)
    # directed simple cycles of length 3..8, canonical start = minimum
    cycles=[]
    def dfs(path):
        last=path[-1]
        if len(path)>=3 and path[0] in adj[last]: cycles.append(tuple(path))
        if len(path)==8: return
        for y in adj[last]:
            if y>path[0] and y not in path: dfs(path+[y])
    for s in R: dfs([s])
    return R,adj,corank,cycles,rk
def randform(d,q):
    return mk(d,{(i,j):(random.randrange(1<<d) if random.random()<q else 0) for i in range(d) for j in range(i+1,d)})
def planted(d,L,q):
    t={}
    for i in range(d):
        for j in range(i+1,d):
            if j<L:
                v=(1<<i) if j==i+1 else ((1<<j) if (i==0 and j==L-1) else 0)
            elif i<L:
                v=0
                if random.random()<q:
                    r=random.randrange(4); v=((1<<i) if r&1 else 0)^((1<<((i-1)%L)) if r&2 else 0)
            else:
                v=random.choice([0,1<<i,1<<j]) if random.random()<2*q else 0
            t[(i,j)]=v
    return mk(d,t)
def dsum(d1,B1,d2,B2):
    d=d1+d2; B=[[0]*d for _ in range(d)]
    for i in range(d1):
        for j in range(d1): B[i][j]=B1[i][j]
    for i in range(d2):
        for j in range(d2): B[d1+i][d1+j]=B2[i][j]<<d1
    return B
stats={'forms':0,'cycles':0,'struct_fail':0,'corank_ne_cycles':0,'pairs':0,'dsum_corank_fail':0,'dsum_cycle_fail':0}
by={}; fails={}; bylen={}
def struct(d,B,res):
    R,adj,corank,cycles,rk=res
    stats['forms']+=1; stats['cycles']+=len(cycles)
    for C in cycles: bylen[len(C)]=bylen.get(len(C),0)+1
    if corank!=len(cycles): stats['corank_ne_cycles']+=1
    Rs=set(R)
    for C in cycles:
        L=len(C); ok = rk(list(C))==L; why=set()
        for m in range(1,1<<L):
            x=0
            for i in range(L):
                if m>>i&1: x^=C[i]
            if x in Rs and x not in C: ok=False; why.add('R_2 meets span(C) off C')
        for y in R:
            if y in C: continue
            fr=sum(1 for c in C if y in adj[c]); to=sum(1 for c in C if c in adj[y])
            if fr>=1 and rk(list(C)+[y])==L: ok=False; why.add('arc from C into span(C) off C')
            if fr>1: ok=False; why.add('two arcs from C')
            if fr>=1 and to>0: ok=False; why.add('arc back')
        if not ok: stats['struct_fail']+=1; fails[(L,tuple(sorted(why)))]=fails.get((L,tuple(sorted(why))),0)+1
pool=[]
# all 512 forms of dimension 3
for vals in itertools.product(range(8),repeat=3):
    B=mk(3,{(0,1):vals[0],(0,2):vals[1],(1,2):vals[2]}); res=analyse(3,B); struct(3,B,res); pool.append((3,B,res))
n3sing=sum(1 for p in pool if p[2][2]>0)
print('d = 3: 512 forms,',n3sing,'with corank > 0; corank histogram',sorted({c:sum(1 for p in pool if p[2][2]==c) for c in set(p[2][2] for p in pool)}.items()))
for _ in range(600):
    B=planted(4,3,0.5); res=analyse(4,B); struct(4,B,res); pool.append((4,B,res))
for _ in range(300):
    B=planted(4,4,0.5); res=analyse(4,B); struct(4,B,res); pool.append((4,B,res))
for _ in range(300):
    B=planted(5,random.choice([3,4,5]),0.4); res=analyse(5,B); struct(5,B,res); pool.append((5,B,res))
for _ in range(3000):
    B=randform(4,0.7); res=analyse(4,B); struct(4,B,res); pool.append((4,B,res))
sing=[p for p in pool if p[2][2]>0]; non=[p for p in pool if p[2][2]==0]
print('pool',len(pool),'singular',len(sing))
pairs=[]
s3=[p for p in sing if p[0]==3]
pairs+= [(a,b) for a in s3 for b in s3][:400]
for _ in range(12000): pairs.append((random.choice(sing),random.choice(sing)))
for _ in range(2000): pairs.append((random.choice(sing),random.choice(non)))
for _ in range(500): pairs.append((random.choice(non),random.choice(non)))
for (d1,B1,r1),(d2,B2,r2) in pairs:
    d=d1+d2; B=dsum(d1,B1,d2,B2); res=analyse(d,B); stats['pairs']+=1; stats['sum_points']=stats.get('sum_points',0)+len(res[0])
    key=(d1,d2,r1[2],r2[2]); by[key]=by.get(key,0)+1
    if res[2]!=r1[2]+r2[2]: stats['dsum_corank_fail']+=1; print('CORANK FAIL',B1,B2,res[2],r1[2],r2[2])
    want=sorted(list(r1[3])+[tuple(c<<d1 for c in C) for C in r2[3]])
    if sorted(res[3])!=want: stats['dsum_cycle_fail']+=1; print('CYCLE FAIL',B1,B2)
print(stats)
print('pairs by (d1, d2, corank1, corank2):',sorted(by.items()))

print('cycles of the pool by length:',sorted(bylen.items()))
print('structural exceptions by (L, reason) [for L = 3 the first reason is NOT a claim of 32.1, which assumes L >= 4]:',fails)
