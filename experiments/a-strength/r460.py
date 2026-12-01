# r460.py (round 460): |sigma|=2, L subset of X (L_Y empty). Claims: (i) the only yzw unit is K0 (eps=0, |L|=1,2,3;
# eps=1, |L|=1); (ii) for eps=1, |L|=1 the span is exactly <K0,B>, B=[sigma1 x y]+[sigma2 x y]+[s l y].
# (A first version also claimed (ii) for eps=0; that is false: 87 of 2160 cases at p=7 have dimension 3.)
import sys,random
from itertools import permutations,combinations
src=open('r446.py').read(); exec(src.split("ok=bad=skip=0")[0])
random.seed(11); ok=bad=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d1,d2 in combinations(range(1,p),2):
    s1,s2=gsh(s,d1),gsh(s,d2)
    for rep in range(6):
      x,y=X*p+random.randrange(p),Yg*p+random.randrange(p)
      for (nl,eps) in ((1,0),(2,0),(3,0),(1,1)):
        L=random.sample([X*p+i for i in range(p) if X*p+i!=x],nl)
        P={srt(s1,x),srt(s1,y),srt(s2,x),srt(s2,y)}
        for l in L: P^={srt(s,l)}
        if eps: P^={srt(x,y)}
        sp=yzwspan([[srt(s,x),srt(s,y)],list(P)])
        U,_=units([[srt(s,x),srt(s,y)],list(P)])
        if set(U)!={C(s,x,y)}:
            bad+=1; print('unit violation',(S,X,Yg,d1,d2,x,y,L,eps),U); continue
        if eps==0: ok+=1; continue
        B={C(s1,x,y)}^{C(s2,x,y)}
        for l in L: B^={C(s,l,y)}
        pred=[{C(s,x,y)},B]
        if rk(sp)==rk(pred)==rk(sp+pred)==2: ok+=1
        else:
            bad+=1
            if bad<=3: print('mismatch',(S,X,Yg,d1,d2,x,y,L,eps),rk(sp),rk(pred),rk(sp+pred))
print('p',p,'lam',lam,'|sigma|=2, L in X: claims hold in',ok,'cases; mismatches',bad)
