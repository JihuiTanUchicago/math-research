# r461.py (round 461): |sigma|=k (k=2..4), L subset of X, eps=0. Check (a) Y-group yzw span = <K0,B>,
# B = sum_i [sigma_i x y] + sum_{l in L} [s l y]; (b) the only unit of the full span is K0.
import sys,random
from itertools import permutations,combinations
src=open('r459.py').read(); exec(src.split("oka=bada=okb=badb=0")[0])
random.seed(17); A=[0,0]; Bc=[0,0]
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for k in (2,3,4):
    for rep in range(60):
      ds=random.sample(range(1,p),k); sig=[gsh(s,d) for d in ds]
      x,y=X*p+random.randrange(p),Yg*p+random.randrange(p)
      L=random.sample([X*p+i for i in range(p) if X*p+i!=x],random.randint(1,3))
      P=set()
      for sg in sig: P^={srt(sg,x),srt(sg,y)}
      for l in L: P^={srt(s,l)}
      Pp=[srt(s,x),srt(s,y)]
      Yout=yzw_of_kernel(group_gens(Yg,Pp,P))
      Bv={canon((s,l,y)) for l in L}
      for sg in sig: Bv^={canon((sg,x,y))}
      pred=[{canon((s,x,y))},Bv]
      A[rk(Yout)==rk(pred)==rk(Yout+pred)]+=1
      U,_=units([Pp,list(P)])
      Bc[set(U)=={canon((s,x,y))}]+=1
print('p',p,'lam',lam,'(a) Y-span=<K0,B> ok/bad',A[1],A[0],'; (b) only unit K0 ok/bad',Bc[1],Bc[0])
