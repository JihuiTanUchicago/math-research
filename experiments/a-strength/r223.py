import random,itertools,collections,time,sys
def subspaces(n):
    out=collections.defaultdict(list)
    def rec(piv_from,rows):
        pass
    for d in range(n+1):
        for piv in itertools.combinations(range(n),d):
            free=[[j for j in range(p+1,n) if j not in piv] for p in piv]
            for choice in itertools.product(*[range(1<<len(f)) for f in free]):
                rows=[]
                for p,f,c in zip(piv,free,choice):
                    r=1<<p
                    for t,j in enumerate(f):
                        if c>>t&1: r|=1<<j
                    rows.append(r)
                out[d].append(rows)
    return out
SUB={n:subspaces(n) for n in (1,2,3,4)}
def rank(rows):
    piv={}; 
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    return piv
def sigma(basis,a,b):
    # basis: list of matrices as list of a row-masks over b
    best=min(a,b)
    for alpha in range(a+1):
        for beta in range(b+1):
            if alpha+beta>=best: continue
            ok=False
            for A in SUB[a][a-alpha]:
                # rows combos
                red=[[__import__('functools').reduce(lambda x,y:x^y,[Q[i] for i in range(a) if p>>i&1],0) for p in A] for Q in basis]
                for B in SUB[b][b-beta]:
                    if all(bin(m&q).count('1')%2==0 for R in red for m in R for q in B): ok=True; break
                if ok: break
            if ok: best=alpha+beta
    return best
def rmat(m,n,rng,k=None):
    if k is None: return [[rng.randint(0,1) for _ in range(n)] for _ in range(m)]
    L=[[rng.randint(0,1) for _ in range(k)] for _ in range(m)]; R=[[rng.randint(0,1) for _ in range(n)] for _ in range(k)]
    return [[sum(L[i][t]&R[t][j] for t in range(k))&1 for j in range(n)] for i in range(m)]
def sample(a,b,c,d,r1,r2,rng):
    Om=collections.Counter()
    for _ in range(r1):
        M=rmat(a,d,rng,rng.choice([None,1,2,3])); Mp=rmat(b,c,rng,rng.choice([None,1,2,3]))
        for i in range(a):
            for l in range(d):
                if M[i][l]:
                    for j in range(b):
                        for k in range(c):
                            if Mp[j][k]: Om[(i,j,k,l)]^=1
    for _ in range(r2):
        N=rmat(a,c,rng,rng.choice([None,1,2,3])); Np=rmat(b,d,rng,rng.choice([None,1,2,3]))
        for i in range(a):
            for k in range(c):
                if N[i][k]:
                    for j in range(b):
                        for l in range(d):
                            if Np[j][l]: Om[(i,j,k,l)]^=1
    T=[t for t,v in Om.items() if v]
    rows=collections.defaultdict(int); cols=collections.defaultdict(int)
    for (i,j,k,l) in T: rows[(i,j)]|=1<<(k*d+l); cols[(k,l)]|=1<<(i*b+j)
    Pb=list(rank(rows.values()).values()); Qb=list(rank(cols.values()).values()); r=len(Pb)
    if r==0: return None
    Qm=[[ (q>>(i*b))&((1<<b)-1) for i in range(a)] for q in Qb]; Pm=[[(p>>(k*d))&((1<<d)-1) for k in range(c)] for p in Pb]
    sq=sigma(Qm,a,b); sp=sigma(Pm,c,d)
    return r,sq,sp
rng=random.Random(int(sys.argv[1])); budget=float(sys.argv[2]); t0=time.time(); stats=collections.defaultdict(collections.Counter); viol=[]; tight=[]
confs=[(3,3,3,3),(4,4,4,4),(3,4,4,3),(4,3,3,4),(2,4,4,2),(4,2,2,4),(4,4,3,3),(3,3,4,4)]
while time.time()-t0<budget:
    a,b,c,d=rng.choice(confs); r1,r2=rng.choice([(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)])
    st=rng.getstate(); res=sample(a,b,c,d,r1,r2,rng)
    if not res: continue
    r,sq,sp=res; slack=r+r1+r2-min(r,sq)-min(r,sp); stats[(r1,r2)][slack]+=1
    if slack<0: viol.append(((a,b,c,d),(r1,r2),res))
    if slack==0 and len(tight)<5 and sq>2: tight.append(((a,b,c,d),(r1,r2),res))
for k in sorted(stats): print('(r\',r\'\')=',k,'samples',sum(stats[k].values()),'min slack',min(stats[k]),'slack histogram (low end)',dict(sorted(stats[k].items())[:5]))
print('violations',len(viol),viol[:3]); print('tight with sigma_Q > 2:',tight[:5])
