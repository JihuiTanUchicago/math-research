# r450.py (round 449): (|sigma|,|L|)=(1,2), eps=1, L={g^k x, g^k y}: check that the units are exactly
# K0=[sxy] and [g^j s, x, y] with j=d (k=d) or j=d/2 (k=-d/2), and that no other k gives a second unit.
import sys
from itertools import permutations
sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
ok=bad=0; inv2=pow(2,-1,p); rowsboth=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d)
    for xi in range(p):
      for yi in range(p):
        x,y=X*p+xi,Yg*p+yi
        for k in range(1,p):
          L=[gsh(x,k),gsh(y,k)]
          P={srt(sg,x),srt(sg,y),srt(s,L[0]),srt(s,L[1]),srt(x,y)}
          U,_=units([[srt(s,x),srt(s,y)],list(P)])
          exp={canon((s,x,y))}
          if k==d%p: exp.add(canon((gsh(s,d),x,y)))
          if k==(-d*inv2)%p: exp.add(canon((gsh(s,d*inv2),x,y)))
          if set(U)==exp: ok+=1
          else:
            bad+=1
            if bad<=3: print('mismatch',(s,x,y,sg,L),U,exp)
          if sum(c in rowset for c in U)>=2: rowsboth+=1
print('p',p,'lam',lam,'eps=1, L={g^k x,g^k y}: units as predicted in',ok,'cases, mismatches',bad,'; cases with 2 unit rows',rowsboth)
