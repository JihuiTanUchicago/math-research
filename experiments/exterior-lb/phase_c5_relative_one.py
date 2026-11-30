from phase_c5_triple_gamma import *
from time import monotonic
now=monotonic();ix6={x:i for i,x in enumerate(masks(12,6))}
@lru_cache(None)
def basis6(c):
 A=E.decode2(U[c]);return columns_to_basis([sum(1<<ix6[x] for x in mul(A,{s})) for s in E.quarts])[0]
@lru_cache(None)
def basis4(c):return columns_to_basis(E.wedge_cols(U[c]))[0]
def ann_relative(P,c):
 b=basis6(c);cols=[red(b,sum(1<<ix6[x] for x in mul({s},P))) for s in E.pairs];return columns_to_basis(cols)[1]
hist=Counter();cases=[]
for a,b,c,rad in strong:
 J=[a,b,c,a^b,a^c,b^c,a^b^c]
 A=next(x for x in J if x!=rad);B=next(x for x in J if x not in (rad,A,rad^A))
 P=Q^mul(E.decode2(U[A]),E.decode2(U[B]));ker=ann_relative(P,rad);hist[len(ker)]+=1;cases.append((a,b,c,rad,A,B,P,ker))
print('relative annihilator dimensions',sorted(hist.items()),'seconds',monotonic()-now,flush=True)
res=Counter();found=[]
for a,b,c,rad,A,B,P,ker in cases:
 cb=U[rad];pivot=cb.bit_length()-1
 assert any(v>>pivot&1 for v in ker)
 kk=[v^(cb if v>>pivot&1 else 0) for v in ker];kk=[v for v,w in columns_to_basis(kk)[0].values()]
 assert len(kk)==len(ker)-1
 if len(kk)>19:res['SKIP']+=1;continue
 base=basis4(rad);target=red(base,E.enc(P))
 if target==0:res['ZERO']+=1;found.append((a,b,c,rad,A,B,0,0));continue
 r=0
 for it in range(1,1<<len(kk)):
  r^=kk[(it&-it).bit_length()-1]
  co=[red(base,x) for x in E.wedge_cols(r)];sol=solve(columns_to_basis(co)[0],target)
  if sol is not None:
   diff=E.enc(P)^E.enc(mul(E.decode2(r),E.decode2(sol)));d=solve(base,diff)
   assert d is not None
   assert mul(E.decode2(r),E.decode2(sol))^mul(E.decode2(cb),E.decode2(d))==P
   res['YES']+=1;found.append((a,b,c,rad,A,B,r,sol,d));break
 else:res['NO']+=1
print('relative one-product decisions',res,'witnesses',found[:5],'seconds',monotonic()-now,flush=True)
