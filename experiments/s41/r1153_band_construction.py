# Round 1153: verify Lemma BAND (downward extension) on random instances.
# Given monotone F and sandwich functions D_v (D_v = F on slice v, <= F below v, >= F above v, monotone),
# G_{[t,t]} = D_t, and G_{[w, t]} = (T_{w+1} AND G_{[w+1,t]}) OR (D_w AND Th_{n-w}( G_{[w+1,t]}(x|_{j<-1}) : j=1..n )).
# Claim: G_{[w,t]} is monotone and agrees with F on all slices w..t.
import random
random.seed(11531)
n=8; X=range(1<<n); wt=[bin(x).count('1') for x in X]
def rand_upset(nmin, lo, hi):
    mins=[sum(1<<i for i in random.sample(range(n), random.randint(lo,hi))) for _ in range(nmin)]
    return [int(any((x & a)==a for a in mins)) for x in X]
def is_mono(G):
    return all(G[x] <= G[x | (1<<i)] for x in X for i in range(n))
res=[]; fails=0; total=0
for trial in range(200):
    F=rand_upset(random.randint(4,14),1,5)
    D={}
    for v in range(n+1):
        L=rand_upset(random.randint(1,6),0,max(0,v-1))   # extra slack below v
        A=rand_upset(random.randint(1,6),min(n,v+1),n) if v<n else [0]*(1<<n)
        A=[a if wt[x]>v else 0 for x,a in zip(X,A)]
        D[v]=[(F[x] & (L[x] | (wt[x]>=v))) | A[x] for x in X]
    for t in range(2,n):
        G=D[t][:]
        for w in range(t-1,-1,-1):
            cnt=[sum(G[x | (1<<j)] for j in range(n)) for x in X]
            G=[ (int(wt[x]>=w+1) & G[x]) | (D[w][x] & int(cnt[x]>=n-w)) for x in X]
            total+=1
            ok=all(G[x]==F[x] for x in X if w<=wt[x]<=t) and is_mono(G)
            fails+= (not ok)
print("bands checked",total,"failures",fails)
open('r1153_out3.txt','w').write(f"n={n}, 200 random monotone F with random two-sided sandwich D_v; bands [w,t] for all 0<=w<t<=7 built by downward extension: checked {total}, failures {fails}\n")
