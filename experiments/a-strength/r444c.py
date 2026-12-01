# r444c.py (round 442): exhaustive (|sigma|,|L|)=(1,1) mixed normal form, s at index 0 (translation g), all group
# assignments, x, y, sigma, l, eps in the given list. Reports max #units and max #unit rows.
import sys,time
EPS=[int(e) for e in sys.argv[3].split(',')]; PA=sys.argv[4:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
from itertools import permutations
H=Counter(); t0=time.time(); worst=None
PERMS=list(permutations(range(3)))
if PA: PERMS=[PERMS[int(PA[0])]]
for (S,X,Yg) in PERMS:
  s=S*p
  for xi in range(p):
    for yi in range(p):
      x,y=X*p+xi,Yg*p+yi
      for sp in range(S*p+1,S*p+p):
        for l in [G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]:
          for eps in EPS:
            P={srt(sp,x),srt(sp,y),srt(s,l)}
            if eps: P^={srt(x,y)}
            U,d=units([[srt(s,x),srt(s,y)],list(P)])
            k=(len(U),sum(c in rowset for c in U)); H[k]+=1
            if worst is None or k>worst[0]: worst=(k,(s,x,y,sp,l,eps))
print('p',p,'lambda',lam,'eps',EPS,'exhaustive (|sig|,|L|)=(1,1): (#units,#unit rows)->',dict(sorted(H.items())),'worst',worst,'time %.0f'%(time.time()-t0))
