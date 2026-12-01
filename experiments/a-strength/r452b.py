# r452b.py (round 452): calibrate the hand-derived span of the (|L_X|,|L_Y|)=(1,1), eps=0 case (incl. chains)
# against the computed span: all group permutations, all d, x, y, l in X, m in Y.
import sys
from itertools import permutations
src=open('r446.py').read(); exec(src.split("ok=bad=skip=0")[0])
ok=bad=0
import os
PERMS=list(permutations(range(3)))
if os.environ.get("PERM"): PERMS=[PERMS[int(os.environ["PERM"])]]
for (S,X,Yg) in PERMS:
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d)
    for xi in range(p):
      for yi in range(p):
        x,y=X*p+xi,Yg*p+yi
        for l in [X*p+i for i in range(p) if X*p+i!=x]:
          for m in [Yg*p+i for i in range(p) if Yg*p+i!=y]:
            pred=[{C(s,x,y)},{C(sg,x,y)}^{C(s,x,m)}^{C(s,l,y)}]
            if l==gsh(x,d): pred.append({C(s,x,gsh(y,-d))}^{C(s,l,m)}^{C(s,gsh(x,-d),y)})
            if l==gsh(x,-2*d): pred.append({C(sg,gsh(x,-d),y)}^{C(s,gsh(x,-d),m)})
            if l==gsh(x,-d):
                V={C(s,l,y)}
                for t in range(X*p,X*p+p):
                    if t!=x: V^={C(sg,t,y)}^{C(s,t,m)}
                pred.append(V)
            if m==gsh(y,d): pred.append({C(s,gsh(x,-d),y)}^{C(s,l,m)}^{C(s,x,gsh(y,-d))})
            if m==gsh(y,-2*d): pred.append({C(sg,x,gsh(y,-d))}^{C(s,l,gsh(y,-d))})
            if m==gsh(y,-d):
                V={C(s,x,m)}
                for t in range(Yg*p,Yg*p+p):
                    if t!=y: V^={C(sg,x,t)}^{C(s,l,t)}
                pred.append(V)
            sp=yzwspan([[srt(s,x),srt(s,y)],[srt(sg,x),srt(sg,y),srt(s,l),srt(s,m)]])
            r1,r2,r3=rk(sp),rk(pred),rk(sp+pred)
            if r1==r2==r3: ok+=1
            else:
                bad+=1
                if bad<=3: print('mismatch',(s,x,y,sg,l,m),r1,r2,r3)
print('p',p,'lam',lam,'(1,1) eps=0: hand span = computed span in',ok,'cases; mismatches',bad)
