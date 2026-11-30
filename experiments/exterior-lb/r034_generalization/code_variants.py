from itertools import combinations, permutations, product
from collections import Counter

def mul(A,B):
 R=set()
 for a in A:
  for b in B:
   if not a&b:R^={a|b}
 return R

def rank(cols):
 B={}
 for S in cols:
  S=set(S)
  while S:
   m=max(S)
   if m not in B:B[m]=S;break
   S^=B[m]
 return B

def in_image(S,B):
 S=set(S)
 while S:
  m=max(S)
  if m not in B:return False
  S^=B[m]
 return True

def variants(p,lam):
 def v(g,i):return 1<<(g*p+i%p)
 def tr(m,b):
  z=0
  while m:
   x=m&-m;m^=x;i=x.bit_length()-1;g,j=divmod(i,p);z|=v(g,j+b*[1,1,lam][g])
  return z
 def orb(S):
  R=set()
  for b in range(p):R^={tr(m,b) for m in S}
  return R
 F={v(0,0)|v(1,0)}
 T=[{v(0,b)|v(1,a+b)|v(2,a+lam*b) for b in range(p)} for a in range(p)]
 out=[]
 for t in range(p):
  G={v(0,0)|v(1,1),v(1,0)|v(2,t)}
  assert not orb(mul(F,G))
  B=rank(orb(mul({1<<j},H)) for H in (F,G) for j in range(3*p))
  rows=[a for a in range(p) if in_image(T[a],B)]
  out.append((t,len(B),rows))
 print('variants',p,lam,out,flush=True)
 return max(len(r) for _,_,r in out)

def anh(p,lam):
 r=[0,1,pow(lam,-1,p)]
 return sorted({(r[j]-r[i])*pow((r[k]-r[i])%p,-1,p)%p for i,j,k in permutations(range(3))})

def heights(p,lam,k):
 def v(g,i):return 1<<(g*p+i%p)
 rows=[[v(0,a)|v(1,b)|v(2,a+b)|v(3,a+lam*b) for b in range(p)] for a in range(k)]
 dp=[{0}]+[set() for _ in range(k)]
 for a,R in enumerate(rows):
  for j in range(a+1,0,-1):dp[j]^=mul(dp[j-1],set(R))
 return [len(s) for s in dp]

def cubic_heights(p,lam,k):
 def v(g,i):return 1<<(g*p+i%p)
 hist=Counter()
 for c in range(1,1<<k):
  dp=[{0}]+[set() for _ in range(p)]
  for b in range(p):
   R={v(0,b)|v(1,a+b)|v(2,a+lam*b) for a in range(k) if c>>a&1}
   for j in range(b+1,0,-1):dp[j]^=mul(dp[j-1],R)
  h=max(j for j,s in enumerate(dp) if s)
  hist[h]+=1
 return dict(sorted(hist.items()))

def construct(p,lam,k,force_two=False):
 def v(g,i):return 1<<(g*p+i%p)
 factors=[];J={v(3,d)|v(3,d+1) for d in range(p)};XJ=set();DX={}
 def D(h):return {v(1,b)|v(3,2*b+h+s) for b in range(p) for s in (-1,1)}
 stride=3 if lam==2 and not force_two else 2
 for r in range(0,k,stride):
  m=min(stride,k-r)
  if m==1:
   factors.extend([({v(0,r)|v(1,b)},{v(2,r+b)|v(3,r+lam*b)}) for b in range(p)])
  elif stride==3:
   for b in range(p):
    A={v(0,r)|v(1,b),v(0,r)|v(1,b+1),v(1,b)|v(2,r+1+b)}
    if m==3:A.add(v(0,r+2)|v(3,r+2*b+2))
    B={v(0,r)|v(1,b),v(0,r)|v(1,b-1),v(0,r)|v(3,r+2*b+2),v(0,r+1)|v(3,r+2*b+1),v(1,b)|v(2,r+2+b),v(2,r+1+b)|v(3,r+2*b+2)}
    factors.append((A,B))
   DX.setdefault(r,set()).add(v(0,r)|v(0,r+1))
   if m==3:
    DX.setdefault(r+3,set()).add(v(0,r)|v(0,r+2));XJ.add(v(0,r+1)|v(0,r+2))
  else:
   for b in range(p):
    F=v(1,b)|v(2,r+b);G1=v(1,b)|v(2,r+1+b);G2=v(2,r+b)|v(3,r+1+lam*b)
    factors.append(({F,v(0,r+1)|v(3,r+1+lam*b)},{G1,G2,v(0,r)|v(3,r+lam*b)}))
   XJ.add(v(0,r)|v(0,r+1))
 for h,x in DX.items():factors.append((x,D(h)))
 if XJ:factors.append((XJ,J))
 R=set()
 for A,B in factors:R^=mul(A,B)
 Q={v(0,a)|v(1,b)|v(2,a+b)|v(3,a+lam*b) for a in range(k) for b in range(p)}
 assert R==Q,(p,lam,k,len(R^Q))
 return len(factors)

if __name__=='__main__':
 for p in (11,13):
  for lam in (2,3,4):
   print('cross-ratio',p,lam,anh(p,lam));print('max',variants(p,lam));print('full construction',construct(p,lam,p))
 for p in (5,7):
  for k in range(1,min(p,6)+1):
   print('subform',p,k,'gamma support counts',heights(p,2,k),'upper',construct(p,2,k),flush=True)
   print('cubic heights',p,k,cubic_heights(p,2,k),flush=True)
  print('two-row tiling',p,4,construct(p,2,4,True))
