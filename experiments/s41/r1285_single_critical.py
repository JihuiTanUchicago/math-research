# Lemma CSV (R342) checks.
# (1) For f(U) = [x in U][|Abar cap U| >= r] on subsets U of K (|K| = k, |Abar cap K| = m), the U-expansion tail
#     sum_{U inside K, |U| >= v0} mu_f(U) equals A(m, r, v0 - 1) = sum_{j >= v0-1} (-1)^(j-r) C(m, j) C(j-1, r-1).
# (2) sum_{r=1}^{m} A(m, r, s) = 0 for s >= 2.
import itertools, math
def A(m,r,s): return sum(math.comb(m,j)*(-1)**(j-r)*math.comb(j-1,r-1) for j in range(max(s,r),m+1))
bad=0; cases=0
for k in range(2,9):
  for m in range(0,k):
    K=list(range(k)); x=0; Abar=set(range(1,1+m))
    for r in range(1,k+1):
      f={}
      for t in range(k+1):
        for U in itertools.combinations(K,t):
          f[frozenset(U)]=int(x in U and len(Abar & set(U))>=r)
      for v0 in range(2,k+2):
        tail=0
        for U,val in f.items():
          if len(U)>=v0:
            mu=sum((-1)**(len(U)-len(V))*f[frozenset(V)] for t in range(len(U)+1) for V in itertools.combinations(sorted(U),t))
            tail+=mu
        cases+=1
        if tail!=A(m,r,v0-1): bad+=1
print("(1) cases",cases,"mismatches",bad)
z=all(sum(A(m,r,s) for r in range(1,m+1))==0 for m in range(0,30) for s in range(2,12))
print("(2) sum_r A(m,r,s)=0 for m<30, 2<=s<12:",z)
for s in [2,4,6]:
  print("s=",s,"A(8,r,s) r=1..8:",[A(8,r,s) for r in range(1,9)])
