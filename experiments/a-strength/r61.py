# Round 61: which quartics in 6 variables have several factorisations W = AB into quadrics?
# A 2-dim space <A,B> has a well defined product (AB = A(A+B) = (A+B)B).
import itertools, numpy as np, time
N=6
quad=[sum(1<<i for i in c) for c in itertools.combinations(range(N),2)]   # 15
quar=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]   # 15
qi={m:i for i,m in enumerate(quar)}
# product table of monomials
tab=[[ (1<<qi[a|b]) if a&b==0 else 0 for b in quad] for a in quad]
def rank_quad(bits):
    M=[0]*N
    for k,q in enumerate(quad):
        if (bits>>k)&1:
            i,j=[t for t in range(N) if (q>>t)&1]; M[i]^=1<<j; M[j]^=1<<i
    piv={}; r=0
    for v in M:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
# dual rank of a quartic: complement monomials give a quadric
def dual_rank(w):
    bits=0
    for k,m in enumerate(quar):
        if (w>>k)&1:
            comp=((1<<N)-1)^m; bits|=1<<quad.index(comp)
    return rank_quad(bits)
t0=time.time()
count=np.zeros(1<<15,dtype=np.int64)
idx=np.arange(1<<15,dtype=np.int64)
for A in range(1,1<<15):
    cols=[0]*15
    for i in range(15):
        if (A>>i)&1:
            for j in range(15): cols[j]^=tab[i][j]
    P=np.zeros(1<<15,dtype=np.int64)
    for j in range(15):
        P[1<<j:1<<(j+1)]=P[0:1<<j]^cols[j]
    # exclude B = 0 and B = A
    P[0]=-1; P[A]=-1
    count+=np.bincount(P[P>=0],minlength=1<<15)
spaces=count//6
print('time %.0fs'%(time.time()-t0))
byorb={}
for w in range(1,1<<15):
    byorb.setdefault(dual_rank(w),set()).add(int(spaces[w]))
for r in sorted(byorb): print('quartics of dual rank',r,': number of factor spaces',sorted(byorb[r]))
print('zero product: number of 2-dim spaces with AB = 0:',int(spaces[0]))
# list the factor spaces of one representative per orbit, with ranks of the three members
reps={}
for w in range(1,1<<15):
    reps.setdefault(dual_rank(w),w)
for r,w in sorted(reps.items()):
    kinds={}
    for A in range(1,1<<15):
        # solve AB = w for B: brute over B > A to count each space once per ordered min
        cols=[0]*15
        for i in range(15):
            if (A>>i)&1:
                for j in range(15): cols[j]^=tab[i][j]
        P=np.zeros(1<<15,dtype=np.int64)
        for j in range(15): P[1<<j:1<<(j+1)]=P[0:1<<j]^cols[j]
        Bs=np.nonzero(P==w)[0]
        for B in Bs:
            B=int(B)
            if B==0 or B==A: continue
            if A<B and A<(A^B):
                key=tuple(sorted([rank_quad(A),rank_quad(B),rank_quad(A^B)]))
                kinds[key]=kinds.get(key,0)+1
    print('dual rank',r,'representative: factor spaces by member ranks',kinds,flush=True)
