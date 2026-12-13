# Second AI audit, run 211 (third unit): Section 30 of proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md.
# (a) Pairing lemma R786 (i) over F2: N n x n of corank r, right kernel basis k_b, rows i_1..i_r replaced by
#     N_i + delta_a.  Claim: N' invertible iff the unmodified rows are independent and W = (delta_a . k_b) is
#     invertible.  Random test, n <= 9, all coranks that occur.
# (b) Remark Y2 of run 156 recomputed with the formula of 31.6: symmetric g on a star with m edges,
#     ratio C(m,2) |c2| / D^2 for g = e_2 and g = e_1 + e_2 (D = 2): 0.625 at m = 5, 21/32 at m = 7.
import random
from math import comb
from fractions import Fraction
random.seed(30211)
def rk(rows):
    b=[]
    for v in rows:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
def kernel(rows,n):       # right kernel basis of the matrix with the given rows (bit j = column j)
    # brute force over all vectors (n <= 9)
    ker=[x for x in range(1,1<<n) if all(bin(r&x).count('1')%2==0 for r in rows)]
    b=[]
    for v in ker:
        w=v
        for u in b: w=min(w,w^u)
        if w: b.append(v)
    # reduce to an independent set
    out=[]; red=[]
    for v in ker:
        w=v
        for u in red: w=min(w,w^u)
        if w: red.append(w); out.append(v)
    return out
stats={}; bad=0; tot=0
for trial in range(60000):
    n=random.randint(2,9)
    r0=random.randint(0,n)
    # random matrix of rank about n - r0
    basis=[random.randrange(1,1<<n) for _ in range(n-r0)]
    rows=[]
    for i in range(n):
        v=0
        for b in basis:
            if random.random()<0.5: v^=b
        rows.append(v)
    r=n-rk(rows)
    if r==0: continue
    K=kernel(rows,n); assert len(K)==r
    idx=random.sample(range(n),r)
    delta=[random.randrange(1<<n) for _ in range(r)]
    new=list(rows)
    for a,i in enumerate(idx): new[i]^=delta[a]
    inv=(rk(new)==n)
    unmod=[rows[i] for i in range(n) if i not in idx]
    W=[sum((bin(delta[a]&K[b]).count('1')%2)<<b for b in range(r)) for a in range(r)]
    pred=(rk(unmod)==n-r) and (rk(W)==r)
    tot+=1; key=(r,inv); stats[key]=stats.get(key,0)+1
    if inv!=pred: bad+=1; print('PAIRING FAIL',n,rows,idx,delta)
print('(a) pairing lemma: cases',tot,'mismatches',bad,'; (corank, N invertible after modification):',sorted(stats.items()))
def c2(m,g): return Fraction(sum((-1)**g(w)*(comb(m-2,w)-2*(comb(m-2,w-1) if w>=1 else 0)+(comb(m-2,w-2) if w>=2 else 0)) for w in range(m+1)),2**m)
for m in (5,6,7,8):
    print('(b) star with',m,'edges, D = 2: ratio C(m,2)|c2|/4 for g = e_2:',comb(m,2)*abs(c2(m,lambda w:comb(w,2)%2))/4,'; for g = e_1 + e_2:',comb(m,2)*abs(c2(m,lambda w:(w+comb(w,2))%2))/4)
