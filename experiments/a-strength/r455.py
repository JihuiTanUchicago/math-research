# r455.py (round 455): |sigma|=1, |L|=NL exhaustive for one group permutation: (#units,#unit rows) histogram and
# the family keys (eps, sorted (group,k)) of two-unit configurations, l = g^{kd} a.  Also checks, for |L|=3 family
# L={g^-d a, g^-2d a, g^-2d b}, that the second unit is [sigma x y].
import sys
from itertools import permutations,combinations
NL=int(sys.argv[3]); PA=sys.argv[4:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]
rowset=set(canon((0,p+a,2*p+a)) for a in range(p))
S,X,Yg=list(permutations(range(3)))[int(PA[0])]
s=S*p; H=Counter(); F=Counter(); sigunit=Counter()
def kof(l,a,d): return ((l-a)*pow(SH[l//p]*d,-1,p))%p
for xi in range(p):
  for yi in range(p):
    x,y=X*p+xi,Yg*p+yi
    Ls=[G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]
    for di in range(1,p):
      sp=s+(SH[S]*di)%p
      for L in combinations(Ls,NL):
        for eps in (0,1):
          P={srt(sp,x),srt(sp,y)}
          for l in L: P^={srt(s,l)}
          if eps: P^={srt(x,y)}
          U,_=units([[srt(s,x),srt(s,y)],list(P)])
          H[(len(U),sum(c in rowset for c in U))]+=1
          if len(U)==2:
            key=(eps,tuple(sorted((('X' if l//p==X else 'Y'),kof(l,x if l//p==X else y,di)) for l in L)))
            F[key]+=1
            sigunit[canon((sp,x,y)) in U]+=1
print('p',p,'lam',lam,'|L|',NL,'perm',PA[0],'(#units,#unit rows)->',dict(sorted(H.items())))
print(' second unit equals [sigma x y]:',dict(sigunit))
for k,v in sorted(F.items(),key=lambda kv:-kv[1])[:12]: print('  family',k,v)
