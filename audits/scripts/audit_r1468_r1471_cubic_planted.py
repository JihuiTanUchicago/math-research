# Second AI audit, run 112: Sections 329 to 332 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R511 (ii) BIASED-VDC, R512 CUBIC-BOUND, R513 ACTIVATION, R514 RESPONSE).  Independent of experiments/s41.
# Needs numpy only for part C.  Run: python3 audits/scripts/audit_r1468_r1471_cubic_planted.py
import itertools, math, random
random.seed(1120)
def rank_rows(rows):
    r=0; rows=list(rows)
    while rows:
        p=rows.pop()
        if p==0: continue
        r+=1; low=p&-p
        rows=[x^p if x&low else x for x in rows]
    return r
def ev(mons,x): # GF(2) polynomial given as list of bitmask monomials
    s=0
    for m in mons:
        if x&m==m: s^=1
    return s
def wt(x,N,ps):
    w=1.0
    for i in range(N): w*=ps[i] if x>>i&1 else 1-ps[i]
    return w
# ---- A. R511 (ii) identity and R512 (ii) bound, exact, random forms of degree <= 3, several p
worstA=0.0; viol=0; tightest=9.0; nA=0
for trial in range(60):
    N=random.choice([5,6,7]); p=random.choice([math.exp(-2),0.3,0.5,0.05])
    mons=set()
    for _ in range(random.randint(1,3*N)):
        d=random.choice([1,2,3,3,3]); mons.add(sum(1<<i for i in random.sample(range(N),d)))
    mons=list(mons); ps=[p]*N
    E=sum(wt(x,N,ps)*(-1)**ev(mons,x) for x in range(1<<N)); lhs=E*E
    pt=p*p/(p*p+(1-p)**2); rhs=0.0; bnd=0.0
    cub=[m for m in mons if bin(m).count('1')==3]
    for h in range(1<<N):
        ph=wt(h,N,[2*p*(1-p)]*N)
        mu=[0.5 if h>>i&1 else pt for i in range(N)]
        rhs+=ph*sum(wt(x,N,mu)*(-1)**(ev(mons,x)^ev(mons,x^h)) for x in range(1<<N))
        # M_h restricted to supp h: (M_h)_jk = sum_i c_ijk h_i
        rows=[0]*N
        for m in cub:
            idx=[i for i in range(N) if m>>i&1]
            for i in idx:
                if h>>i&1:
                    j,k=[t for t in idx if t!=i]; rows[j]^=1<<k; rows[k]^=1<<j
        r=rank_rows([rows[j]&h for j in range(N) if h>>j&1])
        assert r%2==0
        bnd+=ph*2**(-r/2)
    worstA=max(worstA,abs(lhs-rhs)); viol+=(lhs>bnd+1e-12); tightest=min(tightest,bnd-lhs); nA+=1
print(f"A. {nA} random forms (N 5-7, p in e^-2, .05, .3, .5): max |E^2 - vdC identity| = {worstA:.2e}; violations of R512 (ii): {viol}; smallest slack {tightest:.4f}")
# ---- B. R512 (i): heterogeneous quadratic bound, and the good-matching product bound
violB=violM=0; nB=nM=0
for trial in range(300):
    N=random.choice([4,5,6]); a=[0]*N; quad=[]
    for i,j in itertools.combinations(range(N),2):
        if random.random()<0.5: a[i]|=1<<j; a[j]|=1<<i; quad.append((1<<i)|(1<<j))
    lin=[1<<i for i in range(N) if random.random()<0.3]
    ps=[random.choice([0.5,0.5*random.random(),0.1]) for _ in range(N)]
    E=abs(sum(wt(x,N,ps)*(-1)**ev(quad+lin,x) for x in range(1<<N)))
    R={S:rank_rows([a[i]&S for i in range(N) if S>>i&1]) for S in range(1<<N)}
    bnd=sum(wt(S,N,[2*t for t in ps])*2**(-R[S]/2) for S in range(1<<N))
    nB+=1; violB+=(E>bnd+1e-12)
    # good matchings: all perfect matchings of all even vertex subsets W with every union of pairs nonsingular
    def pms(vs):
        if not vs: yield []; return
        v0=vs[0]
        for t in vs[1:]:
            for rest in pms([z for z in vs[1:] if z!=t]): yield [(v0,t)]+rest
    full=R[(1<<N)-1]//2
    for W in itertools.combinations(range(N),2*full):
        for mu in pms(list(W)):
            if all(R[sum((1<<u)|(1<<v) for u,v in J)]==2*len(J) for k in range(1,full+1) for J in itertools.combinations(mu,k)):
                prod=1.0
                for u,v in mu: prod*=1-2*ps[u]*ps[v]
                nM+=1; violM+=(E>prod+1e-12)
print(f"B. {nB} random heterogeneous quadratic forms: violations of |E| <= E_S 2^(-rank/2): {violB}; good matchings tested {nM}, violations of the product bound: {violM}")
# ---- C. planted tables of Sections 331 and 332 (triangle parity; exact also for K_7)
import numpy as np
def planted(n,ks,p=math.exp(-2)):
    E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}; M=len(E)
    x=np.arange(1<<M,dtype=np.int64); pc=np.zeros(1<<M,dtype=np.int64)
    for i in range(M): pc+=(x>>i)&1
    w=p**pc*(1-p)**(M-pc)
    tris=[(1<<eid[(a,b)])|(1<<eid[(a,c)])|(1<<eid[(b,c)]) for a,b,c in itertools.combinations(range(n),3)]
    def P(z):
        s=np.zeros(z.shape,dtype=np.int64)
        for t in tris: s^=((z&t)==t)
        return s
    sx=1-2*P(x); EX=float((w*sx).sum()); out=[]
    for k in ks:
        Ks=list(itertools.combinations(range(n),k)); G=np.zeros(1<<M)
        for K in Ks:
            mk=sum(1<<eid[e] for e in itertools.combinations(K,2)); G+=(1-2*P(x|mk))*sx
        G=G/len(Ks)-1
        EY=float((w*sx*(G+1)).sum()); adv=abs(EY-EX)/2; flip=-float((w*G).sum())/2; l2=math.sqrt(float((w*G*G).sum()))/2
        act=0.0
        for t in tris:
            for K in Ks:
                mk=sum(1<<eid[e] for e in itertools.combinations(K,2)); act+=(p**bin(t&~mk).count('1')-p**3)/len(Ks)
        assert G.min()>=-2-1e-12 and G.max()<=1e-12 and adv<=flip+1e-12 and flip<=act+1e-12 and adv<=l2+1e-12 and flip<=l2+1e-12
        assert abs(adv-abs(float((w*sx*G).sum()))/2)<1e-12
        bound=len(tris)*8*(k*(k-1)/(n*(n-1)))
        assert act<=bound
        out.append((k,EY,adv,flip,l2,act))
    return EX,out
for n,ks in ((6,(3,4)),(7,(3,4,5))):
    EX,out=planted(n,ks)
    for k,EY,adv,flip,l2,act in out:
        print(f"C. K_{n}, k={k} (exact): E_X={EX:+.4f} E_Y={EY:+.4f} adv={adv:.4f} P[flip]={flip:.4f} ||G||_2/2={l2:.4f} Act={act:.4f} adv/P[flip]={adv/flip:.3f}")
