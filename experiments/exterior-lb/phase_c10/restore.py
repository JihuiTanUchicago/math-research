from graph import *
from functools import reduce
from operator import xor
from collections import Counter
def wedge_lin(a,b):return mul({1<<i for i in indices(a)},{1<<i for i in indices(b)})
def transform(S,imgs):
 out=set()
 for m in S:
  z={0}
  for i in indices(m):z=mul(z,{1<<j for j in indices(imgs[i])})
  out^=z
 return out
def reduce_mod(b,x):
 for j,(u,w) in sorted(b.items(),reverse=True):
  if x>>j&1:x^=u
 return x
def solve4(B,h,a):
 n=7;ij=list(combinations(range(4),2));rows=[0]*4
 for k in indices(h):i,j=ij[k];rows[i]^=1<<j;rows[j]^=1<<i
 ix={x:i for i,x in enumerate(masks(n,3))};v=[]
 for i in range(4):
  p=set()
  for j in indices(rows[i]):p^=B[j]
  v.append([sum(1<<ix[x] for x in mul({1<<k},p)) for k in range(n)])
 target=reduce(xor,(v[i][j] for i in range(3) for j in indices(a[i])),0)
 bs,ker=columns_to_basis(v[3]);s=solve(bs,target);assert s is not None
 return [s^k for k in span(ker)]
def main():
 hist=Counter();records=set();c3=masks(9,3);ix={x:i for i,x in enumerate(c3)};enc=lambda p:sum(1<<ix[x] for x in p)
 Tenc=list(map(enc,T));E=ext(7);E9=ext(9);i9={p:i for i,p in enumerate(E9.pairs)};encode2=lambda q:sum(1<<i9[x] for x in q)
 out=open('pure-candidates.txt','w')
 for line in open('graph-a-survivors.txt'):
  lam,c,orb,n,d,*v=map(int,line.split());assert n==7 and d==4
  ws,ds=split(lam,c);B=[E.decode2(x) for x in v[:4]];pi={q:i for i,q in enumerate(E.pairs)};m=lambda x:sum(1<<pi[t] for t in x)
  fourth=next(b for b in B if len(rref(list(map(m,ds+[b]))))==4);B=ds+[fourth];h,aa=v[4:];a=[(aa>>(7*i))&127 for i in range(3)];f=[a[i]^ws[i] for i in range(3)]
  p=(lam&-lam).bit_length()-1;L=[(1<<i)^((1<<p) if lam>>i&1 else 0) for i in range(9) if i!=p];c0=sum(1<<(j-(j>p)) for j in indices(c) if j!=p);q=(c0&-c0).bit_length()-1;K=[v for i,v in enumerate(L) if i!=q];kl=lambda z:reduce(xor,(K[i] for i in indices(z)),0)
  assert reduce(xor,(L[i] for i in indices(c0)),0)==c
  z=1<<p
  for f3 in solve4(B,h,f):
   hist['graph lifts']+=1;U=[transform(b,K)^wedge_lin(c,kl(w)) for b,w in zip(B,f+[f3])];ij=list(combinations(range(4),2))
   res=set()
   for k in indices(h):i,j=ij[k];res^=mul(U[i],U[j])
   assert not res
   I,_=columns_to_basis([enc(mul({1<<j},b)) for b in U for j in range(9)])
   Lpairs=[wedge_lin(u,v) for u,v in combinations(L,2)];Cfixed=wedge_lin(z,c)
   for tt in range(8):
    hist['degree-one instances']+=1
    A=[kl(a[i])^(c if tt>>i&1 else 0) for i in range(3)]
    def joint(xs):return reduce(xor,(reduce_mod(I,x)<<(84*i) for i,x in enumerate(xs)),0)
    cols=[joint([enc(mul({1<<j for j in indices(a)},b)) for a in A]) for b in Lpairs]
    target=joint([Tenc[i]^enc(mul({1<<j for j in indices(A[i])},Cfixed)) for i in range(3)])
    bas,ker=columns_to_basis(cols);sol=solve(bas,target)
    if sol is None:continue
    hist['solvable']+=1
    # Any solution would invalidate the asserted exclusion; print it for investigation.
    print('SOLVABLE',lam,c,h,aa,f3,tt,sol,flush=True)
    raise AssertionError('unexpected surviving degree-one instance')
 print('hist',hist,'distinct records',len(records))
 assert hist=={'degree-one instances':7616,'graph lifts':952}
 out.close()
if __name__=='__main__':main()
