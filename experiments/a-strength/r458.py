# r458.py (round 458): exhaustive |sigma|=2, |L|=NL mixed normal form; s at index 0; args p lam NL perm(or -1 for all) xlo xhi.
# (#units,#unit rows) histogram. For perms 0,1 (S = y-group) x at index 0 is WLOG (row shift).
import sys,time
from itertools import permutations,combinations
NL=int(sys.argv[3]); PA=sys.argv[4:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
PERMS=list(permutations(range(3)))
if int(PA[0])>=0: PERMS=[PERMS[int(PA[0])]]
XR=range(int(PA[1]),int(PA[2]))
H=Counter(); t0=time.time()
for (S,X,Yg) in PERMS:
  s=S*p
  for xi in XR:
    for yi in range(p):
      x,y=X*p+xi,Yg*p+yi
      Ls=[G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]
      for sig in combinations(range(S*p+1,S*p+p),2):
        for L in combinations(Ls,NL):
          for eps in (0,1):
            P=set()
            for sp in sig: P^={srt(sp,x),srt(sp,y)}
            for l in L: P^={srt(s,l)}
            if eps: P^={srt(x,y)}
            U,_=units([[srt(s,x),srt(s,y)],list(P)])
            H[(len(U),sum(c in rowset for c in U))]+=1
print('p',p,'lam',lam,'|sigma|=2 |L|',NL,'perm',PA[0],'x',PA[1:],'(#units,#unit rows)->',dict(sorted(H.items())),'time %.0f'%(time.time()-t0))
