# Round 1152: black-box two-slice combination test.
# n-bit inputs, random monotone f, slices w, w+1.  Sandwich circuits (as in Berkowitz):
# D_w = f on slices <= w, >= f above (random monotone overestimate);
# D_{w+1} = f on slices >= w+1, <= f below (random monotone underestimate).
# Question: is there a monotone phi(D_w, D_{w+1}, T_w, T_{w+1}, T_{w+2}) equal to f on slices w and w+1?
# Exhaustive over all 7581 monotone functions of 5 variables; compared with the obstruction
# predicted by Lemma BB2 (a point of type (D_w, D_{w+1}) = (1, 0) with f = 1 on slice w and with f = 0 on slice w+1).
import itertools, random
random.seed(1152)
def mono(k):
    if k==0: return [0,1]
    prev=mono(k-1); N=1<<(k-1); res=[]
    for g0 in prev:
        for g1 in prev:
            if g0 & ~g1 == 0: res.append(g0 | (g1<<N))   # bit index: x_k = high bit
    return res
M5=mono(5); assert len(M5)==7581
n=8; X=range(1<<n); wt=[bin(x).count('1') for x in X]
def rand_upset(nmin, size_lo, size_hi):
    mins=[sum(1<<i for i in random.sample(range(n), random.randint(size_lo,size_hi))) for _ in range(nmin)]
    return [int(any((x & a)==a for a in mins)) for x in X]
stats={'trials':0,'obstruction':0,'phi_exists':0,'mismatch':0}
w=3
for t in range(300):
    f=rand_upset(random.randint(4,12),2,5)
    A=rand_upset(random.randint(1,8),w+1,w+3)          # vanishes on slices <= w
    B=rand_upset(random.randint(1,8),1,w)              # random monotone
    Dw=[f[x]|A[x] for x in X]
    Dw1=[f[x]&(B[x]| (wt[x]>=w+1)) for x in X]
    T=lambda v:[int(wt[x]>=v) for x in X]
    G=[Dw,Dw1,T(w),T(w+1),T(w+2)]
    pts=[x for x in X if wt[x] in (w,w+1)]
    idx=[sum(G[j][x]<<j for j in range(5)) for x in pts]
    ok=any(all(((phi>>i)&1)==f[x] for i,x in zip(idx,pts)) for phi in M5)
    obs=any(wt[x]==w and f[x]==1 and Dw[x]==1 and Dw1[x]==0 for x in pts) and any(wt[x]==w+1 and f[x]==0 and Dw[x]==1 and Dw1[x]==0 for x in pts)
    stats['trials']+=1; stats['obstruction']+=obs; stats['phi_exists']+=ok; stats['mismatch']+= (ok==obs)
print(stats); open('r1152_out.txt','w').write(str(stats)+"\n(mismatch counts trials where phi exists AND obstruction present, or neither)\n")
