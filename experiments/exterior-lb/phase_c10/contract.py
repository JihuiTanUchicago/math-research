import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from pilot import *
from collections import Counter
from functools import lru_cache
N=9
T=[{(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)) for b in range(3)} for a in range(3)]
def contraction(T,l):
 out=set()
 for t in T:
  for i in indices(t&l):out^={t^(1<<i)}
 return out
def project(S,kill,n=9):
 b,_=columns_to_basis(kill);imgs=[];kept=[i for i in range(n) if i not in b]
 for i in range(n):
  v=1<<i
  for p,(x,w) in sorted(b.items(),reverse=True):
   if v>>p&1:v^=x
  imgs.append({1<<kept.index(j) for j in indices(v)})
 out=set()
 for m in S:
  x={0}
  for i in indices(m):x=mul(x,imgs[i])
  out^=x
 return out
def coordinatize(S,lam,c):
 p=(lam&-lam).bit_length()-1
 S0=project(S,[1<<p]);c0=0
 for j in indices(c):
  if j!=p:c0^=1<<(j-(j>p))
 return project(S0,[c0],8) if c else S0
def rref(vs):
 b,_=columns_to_basis(vs)
 return list(v for v,w in b.values())
def span(vs):
 x=[0]
 for v in vs:x += [w^v for w in x]
 return x
@lru_cache(None)
def ext(n):return Exterior(n)
def classify(B,n):
 e=ext(n);pi={q:i for i,q in enumerate(e.pairs)};d=rref([sum(1<<pi[x] for x in b) for b in B]);ds=len(d)
 if ds!=3:return ds,'lowdim',0
 vv=span(d);vs=set(vv);ways=0
 for r in vv[1:]:
  a=next(x for x in vv if x not in (0,r));b=next(x for x in vv if x not in (0,r,a,a^r))
  ab=e.enc(mul(e.decode2(a),e.decode2(b)))
  if not ab:return ds,'zero_pair',0
  ba,ker=columns_to_basis(e.wedge_cols(r));x=solve(ba,ab)
  if x is None:continue
  if x not in vs or any(k not in vs for k in ker):ways+=1
 return ds,'extend' if ways else 'excluded',ways
def admissible():
 for lam in range(1,512):
  B=[contraction(t,lam) for t in T];P=mul(mul(B[0],B[1]),B[2])
  for c in range(512):
   if (lam&c).bit_count()%2:continue
   if P if not c else mul(P,{1<<j for j in indices(c)}):continue
   yield lam,c
def main():
 hist=Counter();cases=Counter()
 for lam,c in admissible():
  Bp=[coordinatize(contraction(t,lam),lam,c) for t in T]
  d,tag,ways=classify(Bp,8 if not c else 7)
  hist[bool(c),d,tag]+=1;cases[tag]+=1
 print('hist',sorted(hist.items()));print('cases',cases)
 assert sum(cases.values())==7914
if __name__=='__main__':main()
