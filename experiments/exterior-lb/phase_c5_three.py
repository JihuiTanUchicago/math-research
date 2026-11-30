from phase_c5_local import *
from time import monotonic
now=monotonic();bases=[None]+[columns_to_basis(E.wedge_cols(a))[0] for a in U[1:]]
def add(basis,other):
 res=dict(basis)
 for c,w in other.values():
  while c:
   j=c.bit_length()-1
   if j in res:c^=res[j][0]
   else:res[j]=(c,0);break
 return res
hist=Counter(); qfound=[];exceptions=[]; count=0
h=sum(1<<uv.index((i,i+1)) for i in range(0,8,2)); q=0
for i in indices(h):q^=cols[i]
for a in range(1,256):
 for b in range(a+1,256):
  if a^b<b:continue
  bs=add(bases[a],bases[b])
  for c in range(b+1,256):
   if min(c^a,c^b,c^a^b)<c or c in (a,b,a^b):continue
   b3=add(bs,bases[c]);d=28-len(columns_to_basis([red(b3,x) for x in cols])[0]);hist[d]+=1;count+=1
   if red(b3,q)==0:qfound.append((a,b,c))
   if d!=18:exceptions.append((a,b,c,d))
print('three-dimensional subspaces',count,'hist',hist,'Q in ideal count',len(qfound),'examples',qfound[:10],'exceptions',exceptions[:10],'seconds',monotonic()-now,flush=True)
