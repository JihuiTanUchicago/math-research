# r445.py (round 443): (|sigma|,|L|)=(1,1): which parameters give a second yzw unit? Histogram of eps, sigma-s, l group,
# and the offset of l relative to x or y, among configurations with 2 units. One group permutation.
import sys
PA=sys.argv[3:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
from itertools import permutations
S,X,Yg=list(permutations(range(3)))[int(PA[0])]
H=Counter(); s=S*p; tot=0
for xi in range(p):
  for yi in range(p):
    x,y=X*p+xi,Yg*p+yi
    for sp in range(S*p+1,S*p+p):
      for l in [G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]:
        for eps in (0,1):
          P={srt(sp,x),srt(sp,y),srt(s,l)}
          if eps: P^={srt(x,y)}
          U,d=units([[srt(s,x),srt(s,y)],list(P)])
          if len(U)==2:
            tot+=1
            if l//p==X: H[(eps,'lX',sp-s,(l-x)%p,'x-y',(xi-yi)%p)]+=1
            else: H[(eps,'lY',sp-s,(l-y)%p,'x-y',(xi-yi)%p)]+=1
print('p',p,'lam',lam,'perm',PA[0],'2-unit configs',tot)
from collections import defaultdict
A=Counter((k[0],k[1],k[2],k[3]) for k in H.elements())
for k,v in sorted(A.items()): print(' (eps,lgroup,sigma-s,l-offset)',k,v)
