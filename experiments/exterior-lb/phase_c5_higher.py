from phase_c5_local import *
from functools import reduce
for k in (3,4,5,6):
 ix=list(combinations(range(8),k));mon={x:i for i,x in enumerate(masks(12,2*k))};cols=[]
 for s in ix:
  p={0}
  for i in s:p=mul(p,E.decode2(ff[i]))
  cols.append(sum(1<<mon[x] for x in p))
 b,ker=columns_to_basis(cols);print('mu degree',k,'rank',len(b),'kernel dim',len(ker),flush=True)
 if k==4 and len(ker)<=18:
  vals=[0]
  for a in ker:vals += [v^a for v in vals]
  ix3={s:i for i,s in enumerate(combinations(range(8),3))}
  hist=Counter()
  for a in vals[1:]:
   c=[0]*8
   for j in indices(a):
    s=ix[j]
    for i in s:c[i]^=1<<ix3[tuple(v for v in s if v!=i)]
   hist[len(columns_to_basis(c)[0])]+=1
  print('nonzero kernel four-vector support ranks',hist,flush=True)
