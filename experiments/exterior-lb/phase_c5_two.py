from phase_c5_local import *
from time import monotonic
now=monotonic();bases=[None]+[columns_to_basis(E.wedge_cols(a))[0] for a in U[1:]]
hist2=Counter();exceptions2=[];count=0
for a in range(1,256):
 for b in range(a+1,256):
  if a^b<b:continue
  basis2=dict(bases[a])
  for c,w in bases[b].values():
   while c:
    j=c.bit_length()-1
    if j in basis2:c^=basis2[j][0]
    else:basis2[j]=(c,0);break
  r=len(columns_to_basis([red(basis2,c) for c in cols])[0]);inter=28-r
  hist2[inter]+=1;count+=1
  if inter!=13:exceptions2.append((a,b,inter))
print('two-dimensional subspaces',count,'intersection histogram',hist2,'exceptions',exceptions2[:30],'seconds',monotonic()-now,flush=True)
