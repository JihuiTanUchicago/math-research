# R034 fixed-pure-seed orbit test. Exact GF(2) elimination.
from itertools import combinations
def mul(A,B):
 R=set()
 for a in A:
  for b in B:
   if not a&b:R^={a|b}
 return R
def run(p):
 # x fixed; y,z,w shift by 1,1,2.
 def v(g,j):return 1<<(g*p+j%p)
 def tr(m,b):
  return sum(v(i//p,i%p+b*(1,1,2)[i//p]) for i in range(3*p) if m>>i&1)
 def orb(S):
  R=set()
  for b in range(p):R^={tr(m,b) for m in S}
  return R
 F={v(0,0)|v(1,1)}
 G={v(0,0)|v(1,2),v(1,1)|v(2,2)}
 assert not orb(mul(F,G))
 basis={}
 def red(S):
  S=set(S)
  while S:
   m=max(S)
   if m not in basis:break
   S^=basis[m]
  return S
 for H in (F,G):
  for j in range(3*p):
   S=red(orb(mul({1<<j},H)))
   if S:basis[max(S)]=S
 good=[]
 for a in range(p):
  T={v(0,b)|v(1,a+b)|v(2,a+2*b) for b in range(p)}
  if not red(T):good.append(a)
 print(p,len(basis),good)

for p in (11,13):run(p)
