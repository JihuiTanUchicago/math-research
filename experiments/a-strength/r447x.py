# r447x.py (round 448): r447 with x-index range: args p lam eps perm xlo xhi
# args: p lam eps-list [perm index]
import sys,time
from itertools import permutations,combinations
EPS=[int(e) for e in sys.argv[3].split(',')]; PA=sys.argv[4:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
PERMS=list(permutations(range(3)))
XR=range(int(PA[1]),int(PA[2])) if len(PA)>2 else range(p)
if PA: PERMS=[PERMS[int(PA[0])]]
H=Counter(); t0=time.time(); worst=None
for (S,X,Yg) in PERMS:
  s=S*p
  for xi in XR:
    for yi in range(p):
      x,y=X*p+xi,Yg*p+yi
      Ls=[G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]
      for sp in range(S*p+1,S*p+p):
        for L in combinations(Ls,2):
          for eps in EPS:
            P={srt(sp,x),srt(sp,y)}
            for l in L: P^={srt(s,l)}
            if eps: P^={srt(x,y)}
            U,d=units([[srt(s,x),srt(s,y)],list(P)])
            k=(len(U),sum(c in rowset for c in U)); H[k]+=1
            if worst is None or k>worst[0]: worst=(k,(s,x,y,sp,L,eps))
print('p',p,'lambda',lam,'eps',EPS,'perms',PA or 'all','exhaustive (|sig|,|L|)=(1,2): (#units,#unit rows)->',dict(sorted(H.items())),'worst',worst,'time %.0f'%(time.time()-t0))
