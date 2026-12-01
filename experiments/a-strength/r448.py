# r448.py (round 446): |sigma|=1, |L|=2, one group permutation: for configurations with 2 yzw units, histogram of
# (eps, groups of l1,l2 relative to x/y, k1, k2) where l = g^{k d} a (a = x or y in the group of l), sigma = g^d s.
import sys
from itertools import permutations,combinations
PA=sys.argv[3:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]
S,X,Yg=list(permutations(range(3)))[int(PA[0])]
s=S*p; H=Counter(); tot=0
def kof(l,a,d):
    G=l//p; return ((l-a)*pow(SH[G]*d,-1,p))%p
for xi in range(p):
  for yi in range(p):
    x,y=X*p+xi,Yg*p+yi
    Ls=[G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]
    for di in range(1,p):
      sp=s+(SH[S]*di)%p; d=di
      for L in combinations(Ls,2):
        for eps in (0,1):
          P={srt(sp,x),srt(sp,y)}
          for l in L: P^={srt(s,l)}
          if eps: P^={srt(x,y)}
          U,_=units([[srt(s,x),srt(s,y)],list(P)])
          if len(U)==2:
            tot+=1
            key=tuple(sorted((('X' if l//p==X else 'Y'),kof(l,x if l//p==X else y,d)) for l in L))
            H[(eps,key)]+=1
print('p',p,'lam',lam,'perm',PA[0],'2-unit configs',tot)
for k,v in sorted(H.items(),key=lambda kv:-kv[1])[:40]: print(' ',k,v)
