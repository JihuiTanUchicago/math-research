import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from pilot import mul,columns_to_basis,indices,masks
from itertools import product,combinations

def lin(p,g,i):return 1<<(g*p+i%p)
def xy(p,g,i,h,j):return lin(p,g,i)|lin(p,h,j)
def target(p,rows=None):return {lin(p,0,a)|lin(p,1,b)|lin(p,2,a+b)|lin(p,3,a+2*b) for a in (range(p) if rows is None else rows) for b in range(p)}
def check(f):
 out=set()
 for a,b in f:out^=mul(a,b)
 return out

def triple(p,r,s=1,three=True):
 x=lambda a:lin(p,0,a); y=lambda b:lin(p,1,b);z=lambda c:lin(p,2,c);w=lambda d:lin(p,3,d)
 res=[]
 for b in range(p):
  A={x(r)|y(b),x(r)|y(b+s),y(b)|z(r+s+b)}
  B={x(r)|y(b),x(r)|y(b-s),x(r)|w(r+2*b+2*s),x(r+s)|w(r+2*b+s),y(b)|z(r+2*s+b),z(r+s+b)|w(r+2*b+2*s)}
  if three:A.add(x(r+2*s)|w(r+2*b+2*s))
  res.append((A,B))
 R01={y(b)|w(2*b+r+s) for b in range(p)}^{y(b)|w(2*b+r-s) for b in range(p)}
 correction=[({x(r)|x(r+s)},R01)]
 if three:
  R02={y(b)|w(2*b+r+2*s) for b in range(p)}^{y(b)|w(2*b+r+4*s) for b in range(p)}
  R12={w(2*b+r+2*s)|w(2*b+r+s) for b in range(p)}
  correction += [({x(r)|x(r+2*s)},R02),({x(r+s)|x(r+2*s)},R12)]
 assert check(res+correction)==target(p,[(r+i*s)%p for i in range(3 if three else 2)])
 return res,correction

def merge(correction):
 d={}
 for a,b in correction:d.setdefault(frozenset(b),set()).symmetric_difference_update(a)
 return [(a,set(b)) for b,a in d.items() if a]

def construct(p):
 k,rem=divmod(p,3);res=[];cor=[]
 for j in range(k):
  f,c=triple(p,3*j);res+=f;cor+=c
 if rem==2:
  f,c=triple(p,3*k,three=False);res+=f;cor+=c
 if rem==1:
  for b in range(p):res.append(({xy(p,0,3*k,1,b)},{xy(p,2,3*k+b,3,3*k+2*b)}))
 F=res+merge(cor);assert check(F)==target(p)
 return F,len(res),len(merge(cor))

def ranklift(F):
 E=sorted(set().union(*(a|b for a,b in F)));idx={x:i for i,x in enumerate(E)};rows=[0]*len(E)
 for A,B in F:
  a=sum(1<<idx[v] for v in A);b=sum(1<<idx[v] for v in B)
  for i in indices(a):rows[i]^=b
  for i in indices(b):rows[i]^=a
 return len(columns_to_basis(rows)[0])//2

def original_check():
 f,c=triple(3,0)
 ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
 pa=masks(12,2);O=[{pa[i] for i in indices(a)} for a in ff];orig=list(zip(O[::2],O[1::2]))
 assert f==[orig[i] for i in (3,2,1)]
 assert check(c)==mul(*orig[0])
 print('R034 original correction equals generalized residual at p=3; seed order b=0,1,2 corresponds product indices 4,3,2')
if __name__=='__main__':
 original_check()
 for p in (3,5,7,11,13,17,19,23,31):
  F,n,k=construct(p);print('p',p,'orbit/single products',n,'merged corrections',k,'total',len(F),'lift half-rank',ranklift(F),'LB12',(p*p+1)//2,'verified',len(target(p)),flush=True)
