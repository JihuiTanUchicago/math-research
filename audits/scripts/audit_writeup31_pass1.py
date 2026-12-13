# Second AI audit, run 211 (second unit): Section 31 of proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md.
# (a) 31.5 (R803): corank N is unchanged by adding an idempotent coordinate (direct sum with the
#     1-dimensional form), tested on all 512 forms of dimension 3 and planted / random forms of
#     dimension 4, 5 (functions of audit_writeup32_pass1_dsum.py are re-implemented here in short form).
# (b) 31.6 (R802): for symmetric f(x) = g(|x|) on N variables every level-2 Fourier coefficient equals
#     c2 = 2^-N sum_m (-1)^g(m) [C(N-2,m) - 2 C(N-2,m-1) + C(N-2,m-2)]; brute force for N <= 10.
import random, itertools
from math import comb
from fractions import Fraction
random.seed(2110)
def corank(d,B):
    NP=1<<d
    def M(x):
        out=[]
        for j in range(d):
            r=0
            for i in range(d):
                if x>>i&1: r^=B[i][j]
            out.append(r)
        return out
    def rk(vs):
        b=[]
        for v in vs:
            for w in b: v=min(v,v^w)
            if v: b.append(v)
        return len(b)
    Ms={x:M(x) for x in range(1,NP)}
    R=[x for x in range(1,NP) if rk(Ms[x])<=2]
    idx={x:i for i,x in enumerate(R)}
    rows=[]
    for x in R:
        m=0
        for y in R:
            r=0
            for j in range(d):
                if y>>j&1: r^=Ms[x][j]
            if r==x: m|=1<<idx[y]
        rows.append(m)
    return len(R)-rk(rows)
def mk(d,vals):
    B=[[0]*d for _ in range(d)]; k=0
    for i in range(d):
        B[i][i]=1<<i
        for j in range(i+1,d): B[i][j]=B[j][i]=vals[k]; k+=1
    return B
def planted(d,L,q):
    vals=[]
    for i in range(d):
        for j in range(i+1,d):
            if j<L: v=(1<<i) if j==i+1 else ((1<<j) if (i==0 and j==L-1) else 0)
            elif i<L:
                v=0
                if random.random()<q:
                    r=random.randrange(4); v=((1<<i) if r&1 else 0)^((1<<((i-1)%L)) if r&2 else 0)
            else: v=random.choice([0,1<<i,1<<j]) if random.random()<2*q else 0
            vals.append(v)
    return mk(d,vals)
forms=[(3,mk(3,v)) for v in itertools.product(range(8),repeat=3)]
forms+=[(4,planted(4,random.choice([3,4]),0.5)) for _ in range(400)]
forms+=[(5,planted(5,random.choice([3,4,5]),0.4)) for _ in range(300)]
forms+=[(4,mk(4,[random.randrange(16) if random.random()<0.7 else 0 for _ in range(6)])) for _ in range(1500)]
bad=0; hist={}
for d,B in forms:
    c=corank(d,B)
    B2=[row+[0] for row in B]+[[0]*d+[1<<d]]
    c2=corank(d+1,B2)
    hist[(d,c)]=hist.get((d,c),0)+1
    if c!=c2: bad+=1; print('R803 FAIL',d,B,c,c2)
print('(a) R803: forms',len(forms),'failures',bad,'; (d, corank) histogram',sorted(hist.items()))
bad=0; n=0
for N in range(2,11):
    for trial in range(40):
        g=[random.randrange(2) for _ in range(N+1)]
        formula=Fraction(sum((-1)**g[m]*(comb(N-2,m)-2*(comb(N-2,m-1) if m>=1 else 0)+(comb(N-2,m-2) if m>=2 else 0)) for m in range(N+1)),2**N)
        for (i,j) in [(0,1),(0,N-1),(N//2,N-1)]:
            if i==j: continue
            tot=0
            for x in range(1<<N):
                tot+=(-1)**(g[bin(x).count('1')]+(x>>i&1)+(x>>j&1))
            n+=1
            if Fraction(tot,2**N)!=formula: bad+=1
print('(b) R802 formula: comparisons',n,'mismatches',bad)
