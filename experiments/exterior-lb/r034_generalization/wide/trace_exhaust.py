from wide_search import *
def main(p,lam):
 n,pairs,cols,T,lab,pure=setup(p,lam);start=monotonic();f=pairs.index((0,p))
 bins={};I=[]
 for i in range(len(pairs)):
  if i==f:continue
  z=pure(f,i)
  if not z:I.append(i)
  else:bins.setdefault(z,[]).append(i)
 assert max(map(len,bins.values()))==2
 paired=[tuple(v) for v in bins.values() if len(v)==2];assert len(paired)==(p-1)//2
 B={}
 for c in cols[f]:add(B,c)
 def qred(x):
  for k in sorted(B,reverse=True):
   if x>>k&1:x^=B[k]
  return x
 cc={i:[qred(z) for z in cols[i]] for i in range(len(pairs))};TT=list(map(qred,T));assert not TT[0] and all(TT[1:]);counts=Counter();best=0
 for size in (1,2,3,4):
  for q in range(size//2+1):
   for PP in combinations(paired,q):
    base=sum(PP,())
    for SS in combinations(I,size-2*q):
     G=base+SS;labs={0,*[lab[i] for i in G]};counts[size,q,'total']+=1
     if len(labs)<3:counts[size,q,'pruned']+=1;continue
     BB={}
     for zs in zip(*(cc[i] for i in G)):
      z=0
      for x in zs:z^=x
      add(BB,z)
     rows=[i for i in labs if not red(BB,TT[i])];counts[size,q,len(rows)]+=1
     if len(rows)>best:best=len(rows);print('best',p,lam,size,rows,[pairs[i] for i in G],flush=True)
     if len(rows)>=3:print('FOUND',p,lam,G,rows,flush=True);return
 print('TRACE DONE',p,lam,'incident edges',len(I),'paired',len(paired),'counts',sorted(counts.items(),key=str),'seconds',round(monotonic()-start,2),flush=True)
if __name__=='__main__':
 p=int(sys.argv[1]);lam=3
 for l in sorted({lam,pow(lam,-1,p),(1-pow(lam,-1,p))%p}):main(p,l)
