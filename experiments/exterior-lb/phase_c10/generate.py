from contract import *
from itertools import permutations,product
def perms():
 ts={frozenset(t) for t in T};out=[]
 for p in permutations(range(3)):
  for pp in product(list(permutations(range(3))),repeat=3):
   f=[3*p[g]+pp[g][i] for g in range(3) for i in range(3)]
   def m(v):return sum(1<<f[i] for i in indices(v))
   if {frozenset(m(x) for x in t) for t in T}==ts:
    out.append([m(i) for i in range(512)])
 return out
def canonical(vs):
 b,_=columns_to_basis(vs);x=[]
 for j,(v,w) in sorted(b.items()):
  for i,u in enumerate(x):
   if v>>(u.bit_length()-1)&1:v^=u
  x.append(v)
 return tuple(x)
def completions(B,n):
 e=ext(n);pi={q:i for i,q in enumerate(e.pairs)};d=canonical([sum(1<<pi[x] for x in b) for b in B]);assert len(d)==3
 vv=span(d);vs=set(vv);out=set()
 for r in vv[1:]:
  a=next(x for x in vv if x not in (0,r));b=next(x for x in vv if x not in (0,r,a,a^r))
  ab=e.enc(mul(e.decode2(a),e.decode2(b)))
  if not ab:out.add(d)
  ba,ker=columns_to_basis(e.wedge_cols(r));x=solve(ba,ab)
  if x is None:continue
  db,_=columns_to_basis(d)
  def red(v):
   for j,(u,w) in sorted(db.items(),reverse=True):
    if v>>j&1:v^=u
   return v
  ks=canonical([red(k) for k in ker]);xx=red(x)
  for z in span(ks):
   v=z^xx
   if v:out.add(canonical([*d,v]))
 return out
def main():
 sy=perms();print('symmetries',len(sy),flush=True);pending=set(admissible())
 hist=Counter();f=open("cover-input.txt","w")
 while pending:
  lam,c=min(pending);orbit={(s[lam],s[c]) for s in sy};assert orbit<=pending;pending-=orbit
  B=[coordinatize(contraction(t,lam),lam,c) for t in T];n=7 if c else 8
  d,tag,ways=classify(B,n)
  if tag=='excluded':hist['excluded']+=len(orbit);continue
  if d!=3:
   hist['lowdim']+=len(orbit);print('remaining lowdim orbit',lam,c,len(orbit));continue
  co=completions(B,n);hist['tested_orbits']+=1;hist['tested_cases']+=len(orbit);hist['completions']+=len(co)
  ix={v:i for i,v in enumerate(masks(n,3))};ts=[sum(1<<ix[x] for x in coordinatize(t,lam,c)) for t in T]
  for u in sorted(co):print(lam,c,len(orbit),n,len(u),*u,*ts,file=f)
 print('hist',hist,flush=True);f.close()
if __name__=='__main__':main()
