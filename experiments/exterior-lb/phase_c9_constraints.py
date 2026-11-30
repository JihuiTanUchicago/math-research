from pilot import *
from collections import Counter
from itertools import product
W=9; E=Exterior(W); T=[{(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)) for b in range(3)} for a in range(3)]
enc=lambda s:sum(1<<x for x in s)
R,ker=columns_to_basis([sum(enc(mul({q},t))<<(512*i) for i,t in enumerate(T)) for q in E.quarts]);print('joint multiplication of quartic by three cubics rank',len(R),'kernel',len(ker))
assert len(R)==81 and len(ker)==45
for i,t in enumerate(T):print('T',i,'rank quartic multiplication',len(columns_to_basis([enc(mul({q},t)) for q in E.quarts])[0]))
def contraction(T,c):
 out=set()
 for t in T:
  for i in indices(t&c):out^={t^(1<<i)}
 return out
hist=Counter();zeros=0;direct=0
for lam in range(1,512):
 B=[contraction(t,lam) for t in T];P=mul(mul(B[0],B[1]),B[2]);p=(lam&-lam).bit_length()-1
 L=[(1<<i)^((1<<p) if lam>>i&1 else 0) for i in range(9) if i!=p]
 rank=len(columns_to_basis([enc(mul(P,{1<<j for j in indices(z)})) for z in L])[0]);hist[8-rank]+=1;zeros+=not P
 for c in range(512):
  if (c&lam).bit_count()%2:continue
  if c==0:direct+=not P
  else:direct+=not mul(P,{1<<j for j in indices(c)})
print('contraction triple zeros',zeros,'linear annihilator dimensions',sorted(hist.items()),'exact allowed (lambda,c) at b=0',direct)
assert hist=={2:316,4:147,6:39,8:9} and zeros==9 and direct==7914
Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
ranks=[len(columns_to_basis([enc(mul({x},Q)) for x in masks(12,k)])[0]) for k in range(9)]
print('Q3 multiplication ranks in degrees 0..8',ranks)
