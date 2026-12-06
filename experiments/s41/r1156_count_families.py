# Round 1156: Lemma CNT. For a family F of raise sets, c(x) = #{B in F : B subset of x}.
# A threshold-count extension step separating slice w from slice w+1 needs min_{|v|=w+1} c(v) > max_{|u|=w} c(u).
# (1) exact averaging bound |F| >= 1 / max_s Delta_s, Delta_s = s (w)_{s-1} / (n)_s;
# (2) exhaustive minimal |F| for small n (sets of size <= 3).
import itertools
from math import perm
def bound(n,w):
    best=max(s*perm(w,s-1)/perm(n,s) for s in range(1,w+2))
    return 1/best, max(range(1,w+2), key=lambda s: s*perm(w,s-1)/perm(n,s))
out=[]
for n,w in [(100,50),(100,80),(100,95),(1000,500),(1000,900),(1000,990)]:
    b,s=bound(n,w); out.append(f"n={n} w={w}: |F| >= {b:.1f} (maximising set size s={s}); n-w={n-w}")
def minimal(n,w,maxs):
    U=[sum(1<<i for i in S) for k in range(1,maxs+1) for S in itertools.combinations(range(n),k)]
    sl=lambda k:[x for x in range(1<<n) if bin(x).count('1')==k]
    A,B=sl(w),sl(w+1)
    for k in range(1,12):
        for F in itertools.combinations(U,k):
            if min(sum((x&b)==b for b in F) for x in B) > max(sum((x&b)==b for b in F) for x in A):
                return k,[bin(b)[2:].zfill(n) for b in F]
    return None
for n,w,maxs in [(5,2,3),(6,3,2),(6,4,3),(7,5,2)]:
    r=minimal(n,w,maxs); out.append(f"exhaustive n={n} w={w} (sets of size <= {maxs}): minimal |F| = {r[0] if r else '>11'}; bound {bound(n,w)[0]:.2f}; example {r[1] if r else ''}")
    print(out[-1],flush=True)
print("\n".join(out)); open('r1156_out.txt','w').write("\n".join(out)+"\n")
