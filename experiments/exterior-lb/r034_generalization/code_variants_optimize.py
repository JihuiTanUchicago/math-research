from code_variants import *
def solve(cols,t):
 B={};ker=[]
 for i,S in enumerate(cols):
  S=set(S);c=1<<i
  while S:
   m=max(S)
   if m not in B:B[m]=(S,c);break
   V,u=B[m];S^=V;c^=u
  if not S:ker.append(c)
 S=set(t);c=0
 while S:
  m=max(S)
  if m not in B:return None,[]
  V,u=B[m];S^=V;c^=u
 return c,ker

def span(L):
 a=[0]
 for x in L:a += [v^x for v in a]
 return a

def opt(p,lam,k,t=1):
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
 F={v(0,0)|v(1,0)};G={v(0,0)|v(1,1),v(1,0)|v(2,t)}
 T=[{v(0,b)|v(1,a+b)|v(2,a+lam*b) for b in range(p)} for a in ([0,1] if k==2 else [p-1,0,1])]
 cols=[orb(mul({1<<j},H)) for H in (G,F) for j in range(3*p)]
 S=[]
 def unpack(x):return ({1<<j for j in range(3*p) if x>>j&1},{1<<j for j in range(3*p) if x>>(j+3*p)&1})
 for T0 in T:
  c,ker=solve(cols,T0);assert c is not None
  S.append([(c^x,*unpack(c^x)) for x in span(ker)])
 best=k*(k-1)//2+1;count=0;example=None
 for ss in product(*S):
  co=[orb(mul(a[1],b[2])^mul(b[1],a[2])) for a,b in combinations(ss,2)]
  r=len(rank(co))
  if r<best:best=r;count=0;example=[x[0] for x in ss]
  if r==best:count+=1
 if k==2:
  B=rank([orb(F),orb(G)]);n0=sum(in_image(orb(mul(a[1],b[2])^mul(b[1],a[2])),B) for a,b in product(*S))
 else:n0=None
 print('fixed template correction',p,lam,k,'fiber',list(map(len,S)),'best rank (no pure x terms)',best,'min count',count,'zero with pure x terms (k2 only)',n0,'example',example,flush=True)
if __name__=='__main__':
 for p in (5,7,11,13):
  opt(p,2,2);opt(p,2,3)
  if p>=11:
   opt(p,3,2);opt(p,4,2)
