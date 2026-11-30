from pilot import *
from collections import Counter
from itertools import combinations
E=Exterior(12)
ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
U=[0]*256
for i in range(1,256):
 b=i&-i;U[i]=U[i^b]^ff[b.bit_length()-1]
uv=list(combinations(range(8),2)); cols=[E.enc(mul(E.decode2(ff[i]),E.decode2(ff[j]))) for i,j in uv]
base,ker=columns_to_basis(cols);print('mu U rank',len(base),'kernel',len(ker),flush=True)
def red(basis,v):
 for j in sorted(basis,reverse=True):
  if v>>j&1:v^=basis[j][0]
 return v
hist=Counter();annhist=Counter();exceptions=[]
for i in range(1,256):
 A=U[i]; ab,ak=columns_to_basis(E.wedge_cols(A));annhist[len(ak)]+=1
 quotient=[red(ab,c) for c in cols];qbase,qker=columns_to_basis(quotient); inter=len(base)-len(qbase)
 hist[inter]+=1
 if inter!=7:exceptions.append((i,inter,len(ak)))
print('intersection histogram',hist,'full annihilator dimension histogram',annhist,'exceptions',exceptions[:100],flush=True)
h=sum(1<<uv.index((i,i+1)) for i in range(0,8,2))
def rank(h):
 r=[0]*8
 for k in indices(h):
  i,j=uv[k];r[i]^=1<<j;r[j]^=1<<i
 return len(columns_to_basis(r)[0])
if len(ker)<22:
 vals=[h]
 for k in ker:vals += [v^k for v in vals]
 print('U fiber ranks',Counter(map(rank,vals)))
