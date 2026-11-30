from code_variants import *

def improved(p,k):
 def v(g,i):return 1<<(g*p+i%p)
 factors=[];corr={}
 def term(key,X,W):
  if key not in corr:corr[key]=[set(),W]
  assert corr[key][1]==W
  corr[key][0]^={X}
 J={v(3,d)|v(3,d+1) for d in range(p)}
 def Y(h):return {v(1,b)|v(3,2*b+h) for b in range(p)}
 for r in range(0,k,3):
  m=min(3,k-r)
  if m==3:
   c=r+1
   for b in range(p):
    A={v(1,b)|v(2,c+b),v(0,c-1)|v(1,b+1),v(0,c+1)|v(3,c+1+2*b)}
    B={v(1,b)|v(2,c+1+b),v(2,c+b)|v(3,c+1+2*b),v(0,c-1)|v(1,b-1),v(0,c)|v(3,c+2*b)}
    factors.append((A,B))
   term(('Y',(c-2)%p),v(0,c-1)|v(0,c),Y(c-2))
   term(('Y',(c+3)%p),v(0,c-1)|v(0,c+1),Y(c+3))
   term(('J',0),v(0,c)|v(0,c+1),J)
  elif m==2:
   for b in range(p):
    factors.append(({v(1,b)|v(2,r+b),v(0,r+1)|v(3,r+1+2*b)},{v(1,b)|v(2,r+1+b),v(2,r+b)|v(3,r+1+2*b),v(0,r)|v(3,r+2*b)}))
   term(('J',0),v(0,r)|v(0,r+1),J)
  else:
   factors.extend([({v(0,r)|v(1,b)},{v(2,r+b)|v(3,r+2*b)}) for b in range(p)])
 factors+= [(X,W) for X,W in corr.values() if X]
 R=set()
 for A,B in factors:R^=mul(A,B)
 Q={v(0,a)|v(1,b)|v(2,a+b)|v(3,a+2*b) for a in range(k) for b in range(p)}
 assert R==Q,(p,k,len(R^Q))
 return len(factors)

def lb12(p,lam):
 def v(g,i):return 1<<(g*p+i%p)
 C=[(a,b,(a+b)%p,(a+lam*b)%p) for a,b in product(range(p),repeat=2)]
 F=[{v(i,c[i])|v(j,c[j]) for i,j in combinations(range(4),2)} for c in C]
 factors=[({v(0,a)|v(1,b) for a,b in product(range(p),repeat=2)},{v(2,a)|v(3,b) for a,b in product(range(p),repeat=2)})]
 while len(F)>1:
  a,b,*F=F;R=set()
  for f in F:R^=f
  factors.append((a^R,b^R))
 Q={sum(v(i,c[i]) for i in range(4)) for c in C};R=set()
 for a,b in factors:R^=mul(a,b)
 assert Q==R
 return len(factors)
if __name__=='__main__':
 for p in (5,7,11,13):
  for k in range(1,min(6,p)+1):print('simplified gadget',p,k,improved(p,k))
 for p in (5,7):
  for lam in (2,3,4):
   for k in range(1,min(p,6)+1):
    print('heights other',p,lam,k,heights(p,lam,k))
 for p in (11,13):
  for lam in (2,3,4):print('LB12 verified',p,lam,lb12(p,lam))
