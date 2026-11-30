from wide_search import *
from functools import reduce
from operator import xor
def solve(cols,t):
 B={};ker=[]
 for i,x in enumerate(cols):
  v=1<<i
  while x:
   j=x.bit_length()-1
   if j not in B:B[j]=(x,v);break
   a,b=B[j];x^=a;v^=b
  if not x:ker.append(v)
 v=0
 while t:
  j=t.bit_length()-1
  if j not in B:return None,ker
  a,b=B[j];t^=a;v^=b
 return v,ker
def span(ks):
 s=[0]
 for k in ks:s += [v^k for v in s]
 return s
def run(p,lam,rows=2):
 n,pairs,cols,T,lab,pure=setup(p,lam);start=monotonic();f=pairs.index((0,p));bins={};I=[]
 for i in range(len(pairs)):
  if i==f:continue
  z=pure(f,i)
  if not z:I.append(i)
  else:bins.setdefault(z,[]).append(i)
 paired=[tuple(v) for v in bins.values() if len(v)==2];assert len(paired)==(p-1)//2
 sh=[1,1,lam];p2={}
 def orb(a,b):return min(tuple(sorted((i//p*p+(i%p+c*sh[i//p])%p for i in (a,b)))) for c in range(p))
 def qbit(a,b):return 0 if a==b else 1<<p2.setdefault(orb(a,b),len(p2))
 qb=[[qbit(a,b) for b in range(n)] for a in range(n)]
 def qmul(a,b):
  z=0
  for i in range(n):
   if a>>i&1:
    for j in range(n):
     if b>>j&1:z^=qb[i][j]
  return z
 def mixed(a,b):
  mask=(1<<n)-1;return qmul(a&mask,b>>n)^qmul(b&mask,a>>n)
 counts=Counter();maxdim=0
 for size in (1,2,3,4):
  for q in range(size//2+1):
   for PP in combinations(paired,q):
    for SS in combinations(I,size-2*q):
     G=sum(PP,())+SS;labs={0,*[lab[i] for i in G]};counts['seeds']+=1
     if len(labs)<rows:continue
     C=[reduce(xor,z,0) for z in zip(*(cols[i] for i in G))]+cols[f];sol={}
     for i in labs:
      v,ker=solve(C,T[i])
      if v is not None:sol[i]=v
     if len(sol)<rows:continue
     counts['covered seeds']+=1;maxdim=max(maxdim,len(ker))
     corr=[qb[pairs[f][0]][pairs[f][1]],reduce(xor,(qb[a][b] for a,b in [pairs[i] for i in G]),0)]
     for inds in combinations(sol,rows):
      counts['row sets']+=1
      i,j=inds[:2]
      for a in span(ker):
       u=sol[i]^a
       if rows==2:
        D=[mixed(u,v) for v in ker]+corr
        z,_=solve(D,mixed(u,sol[j]));counts['linear systems']+=1
        if z is not None:
         v=sol[j]^reduce(xor,(k for h,k in enumerate(ker) if z>>h&1),0)
         print('FOUND',p,lam,'F',pairs[f],'G',[pairs[h] for h in G],'rows',i,j,'mixed masks',u,v,'pure x flags',z>>len(ker),flush=True);return
       else:
        k=inds[2]
        for b in span(ker):
         v=sol[j]^b
         if mixed(u,v):continue
         D=[mixed(u,w)^(mixed(v,w)<<128) for w in ker]
         z,_=solve(D,mixed(u,sol[k])^(mixed(v,sol[k])<<128));counts['linear systems']+=1
         if z is not None:
          w=sol[k]^reduce(xor,(h for l,h in enumerate(ker) if z>>l&1),0)
          assert not(mixed(u,w) or mixed(v,w))
          print('FOUND',p,lam,'F',pairs[f],'G',[pairs[h] for h in G],'rows',i,j,k,'mixed masks',u,v,w,flush=True);return
 print('DONE',p,lam,rows,dict(counts),'max kernel dim',maxdim,'sec',round(monotonic()-start,2),flush=True)
if __name__=='__main__':
 for l in (2,3):
  for k in (2,3):run(5,l,k)
