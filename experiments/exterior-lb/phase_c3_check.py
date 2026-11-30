from itertools import combinations,product
from pilot import mul,columns_to_basis

def rank(cols):return len(columns_to_basis(cols)[0])
def example(p):
 C=[(a,b,(a+b)%p,(a+2*b)%p) for a,b in product(range(p),repeat=2)];N=len(C)
 def pair(c,i,j):return (1<<(i*p+c[i]))|(1<<(j*p+c[j]))
 F=[{pair(c,i,j) for i,j in combinations(range(4),2)} for c in C]
 Q={sum(1<<(i*p+c[i]) for i in range(4)) for c in C}
 masks=[((1<<p)-1)<<(i*p) for i in range(4)]
 def degree(x):return tuple((x&m).bit_count() for m in masks)
 def pattern(rep,*single):return tuple(2 if i==rep else 1 if i in single else 0 for i in range(4))
 for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
  U=[{pair(c,i,j)} for c in C];V=[{pair(c,k,l)} for c in C]
  types={tuple(2 if z in (a,b) else 0 for z in range(4)) for a in (i,j) for b in (k,l)}
  types|={pattern(r,i,j) for r in (k,l)}|{pattern(r,k,l) for r in (i,j)}
  def check_W(types):
   ix={};cols=[]
   for a,b in combinations(range(N),2):
    v=0
    for z in mul(F[a],F[b]):
     if degree(z) in types:v^=1<<ix.setdefault(z,len(ix))
    cols.append(v)
   return len(cols)-rank(cols)
  assert check_W(types)==1
  for pure in combinations(range(4),2):
   t={d for d in types if (d.count(2)==2 and not all(d[r]==2 for r in pure)) or (d.count(2)==1 and all(d[r]!=2 for r in pure))};assert check_W(t)==1
  for I,J,K,L,E in [(i,j,k,l,U),(k,l,i,j,V)]:
   patterns={pattern(r,s,o) for r,s in [(I,J),(J,I)] for o in (K,L)}
   ix={};cols=[]
   for a,b in product(range(N),repeat=2):
    v=0
    for z in mul(F[a],E[b]):
     if degree(z) in patterns:v^=1<<ix.setdefault(z,len(ix))
    cols.append(v)
   assert len(cols)-rank(cols)==N+1
   v=0
   for a,b in product(range(N),repeat=2):
    if a!=b:v^=cols[a*N+b]
    else:assert cols[a*N+b]==0
   assert v==0
  for alpha,beta in product(range(2),repeat=2):
   G=[f^(u if alpha else set())^(v if beta else set()) for f,u,v in zip(F,U,V)]
   out=set()
   for a,b in combinations(range(N),2):out^=mul(G[a],G[b])
   if alpha or beta:assert not out
   else:assert out==Q^mul(set.union(*U),set.union(*V))
   assert out!=Q
  print('p',p,'split',i+1,j+1,'W kernel dimension 1; two pure group variants 6/6; mixed kernel dimensions',N+1,N+1,'graph cases 4/4',flush=True)

def barrier(p):
 rows=[]
 def f(a,b):return int(a==b)
 def g(a,b):return int(b==(a+1)%p)
 for a,b in product(range(p),repeat=2):
  r=0
  for c,d in product(range(p),repeat=2):
   v=(f(a,b)*g(c,d))^(g(a,b)*f(c,d))^(f(a,d)*g(c,b))^(g(a,d)*f(c,b))
   if v:r|=1<<(c*p+d)
  rows.append(r)
 rr=rank(rows);assert rr==p*p-p+2
 print('rectangle perturbation p',p,'rank',rr,'predicted exact rank',p*p-p+2,flush=True)
if __name__=='__main__':
 for p in (3,5,7):example(p)
 for p in (3,5,7,11,13,17,19,23,29,31):barrier(p)
