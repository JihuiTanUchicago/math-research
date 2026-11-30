from generate import *
from collections import Counter
from itertools import combinations

def split(lam,c):
 p=(lam&-lam).bit_length()-1
 c0=sum(1<<(j-(j>p)) for j in indices(c) if j!=p)
 q=(c0&-c0).bit_length()-1
 Bs=[project(contraction(t,lam),[1<<p]) for t in T]
 ws=[sum(project(contraction(b,1<<q),[c0],8)) for b in Bs]
 ds=[project(b,[c0],8) for b in Bs]
 return ws,ds

def graph(B):
 n=7;E=ext(n);ix={x:i for i,x in enumerate(masks(n,3))};ij=list(combinations(range(4),2));p=[E.enc(mul(B[i],B[j])) for i,j in ij];_,hk=columns_to_basis(p)
 for h in span(hk)[1:]:
  rows=[0]*4
  for k in indices(h):i,j=ij[k];rows[i]^=1<<j;rows[j]^=1<<i
  if len(rref(rows))!=4:continue
  cols=[]
  for i in range(4):
   v=set()
   for j in indices(rows[i]):v^=B[j]
   cols += [sum(1<<ix[x] for x in mul({1<<k},v)) for k in range(n)]
  _,ker=columns_to_basis(cols);ks=canonical([v&((1<<21)-1) for v in ker]);yield h,ks

def main():
 hist=Counter();cases=0;hh=Counter();out=open("graph-input.txt","w")
 for row in open('cover-survivors.txt'):
  la,c,orbit,n,d,*v=map(int,row.split())
  assert c and d in (3,4)
  ws,ds=split(la,c);E=ext(7);B=[E.decode2(x) for x in v[:d]];pi={q:i for i,q in enumerate(E.pairs)};m=lambda x:sum(1<<pi[t] for t in x)
  assert len(rref(list(map(m,ds))))==3
  fourth=next(b for b in B if len(rref(list(map(m,ds+[b]))))==4) if d==4 else set();B=ds+[fourth];count=0
  for h,ks in graph(B):
   hist[len(ks)]+=1;count+=1
   print(la,c,orbit,n,d,*v[:d],*v[d:],h,ws[0]|(ws[1]<<7)|(ws[2]<<14),len(ks),*ks,file=out)
  hh[count]+=1;cases+=1
 print('cases',cases,'graph kernel projected dim hist',hist,'h count',hh);out.close()
if __name__=='__main__':main()
