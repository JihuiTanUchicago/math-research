from phase_c5_local import *
from time import monotonic
from collections import Counter
now=monotonic()
q=0
for j in range(0,8,2):q^=E.enc(mul(E.decode2(ff[j]),E.decode2(ff[j+1])))
Q={v for i,v in enumerate(E.quarts) if q>>i&1}
assert len(Q)==9
mons={x:i for i,x in enumerate(masks(12,10))}
trips=list(combinations(range(8),3));tix={s:i for i,s in enumerate(trips)}
cols10=[]
for s in trips:
 z=Q
 for i in s:z=mul(z,E.decode2(ff[i]))
 cols10.append(sum(1<<mons[x] for x in z))
print('triple multiplication rank',len(columns_to_basis(cols10)[0]),flush=True)
pairw={}
for a in range(1,256):
 for b in range(a+1,256):
  if a^b<b:continue
  pw=[(i,j) for i,j in uv if ((a>>i&1)&(b>>j&1))^((a>>j&1)&(b>>i&1))]
  wc=[0]*8
  for i,j in pw:
   for k in range(8):
    if k!=i and k!=j:wc[k]^=cols10[tix[tuple(sorted((i,j,k)))]]
  pairw[a,b]=wc
passed=[];cnt=0
for (a,b),wc in pairw.items():
 for c in range(b+1,256):
  if min(c^a,c^b,c^a^b)<c or c==a^b:continue
  cnt+=1;v=0
  for k in indices(c):v^=wc[k]
  if not v:passed.append((a,b,c))
print('triple count',cnt,'QABC zero',len(passed),'seconds',monotonic()-now,flush=True)
from functools import lru_cache
mon8=masks(12,8);ix8={x:i for i,x in enumerate(mon8)};six=masks(12,6)
@lru_cache(None)
def ideal_basis(c):
 A=E.decode2(U[c]);cs=[]
 for s in six:cs.append(sum(1<<ix8[x] for x in mul(A,{s})))
 return columns_to_basis(cs)[0]
@lru_cache(None)
def qprod(a,b):
 return sum(1<<ix8[x] for x in mul(mul(Q,E.decode2(U[a])),E.decode2(U[b])))
strong=[];rankclasses=Counter()
for a,b,c in passed:
 J=[a,b,c,a^b,a^c,b^c,a^b^c]
 for rad in J:
  A=next(x for x in J if x!=rad);B=next(x for x in J if x not in (rad,A,rad^A))
  if red(ideal_basis(rad),qprod(A,B))==0:strong.append((a,b,c,rad))
print('strong ideal candidates (J,radical line)',len(strong),'examples',strong[:15], 'distinct J',len({x[:3] for x in strong}),'seconds',monotonic()-now,flush=True)
