from itertools import combinations
from collections import Counter
import random,sys
from time import monotonic
def setup(p,lam):
 n=3*p; sh=[1,1,lam]; inv=[pow(s,-1,p) for s in sh]
 def idx(g,j):return g*p+j%p
 def orbit(t):
  return min(tuple(sorted(idx(i//p,i%p+c*sh[i//p]) for i in t)) for c in [-(i%p)*inv[i//p]%p for i in t])
 pairs=[(a,b) for a,b in combinations(range(n),2) if a//p!=b//p]
 cub={};qua={};cols=[]
 for a,b in pairs:
  row=[]
  for j in range(n):
   if j in (a,b):row.append(0);continue
   t=orbit(tuple(sorted((a,b,j))));row.append(1<<cub.setdefault(t,len(cub)))
  cols.append(row)
 T=[1<<cub[orbit((0,p+a,2*p+a))] for a in range(p)]
 lab=[(b-a)%p if a//p==0 and b//p==1 else (b-lam*a)%p if a//p==0 else ((lam*(a%p)-(b%p))*pow(lam-1,-1,p))%p for a,b in pairs]
 def pure(i,j):
  a,b=pairs[i];c,d=pairs[j]
  if len({a,b,c,d})<4:return 0
  t=orbit(tuple(sorted((a,b,c,d))));return 1<<qua.setdefault(t,len(qua))
 return n,pairs,cols,T,lab,pure
def add(B,x):
 while x:
  k=x.bit_length()-1
  if k not in B:B[k]=x;return
  x^=B[k]
def red(B,x):
 while x:
  k=x.bit_length()-1
  if k not in B:return x
  x^=B[k]
 return 0
def main(p,lam,N):
 n,pairs,cols,T,lab,pure=setup(p,lam);rng=random.Random(932+p+lam);counts=Counter();best=0;start=monotonic()
 def test(F,G,kind):
  nonlocal best
  counts[kind,'tested']+=1
  labs={lab[i] for i in F+G}
  if len(labs)<3:return
  val=0
  for i in F:
   for j in G:val^=pure(i,j)
  if val:return
  counts[kind,'valid']+=1
  B={}
  for H in (F,G):
   for j in range(n):
    z=0
    for i in H:z^=cols[i][j]
    add(B,z)
  rows=[i for i in labs if not red(B,T[i])];counts[kind,len(rows)]+=1
  if len(rows)>best:
   best=len(rows);print('BEST',p,lam,kind,best,[[pairs[i] for i in H] for H in (F,G)],rows,flush=True)
  if len(rows)>=3:print('THREE',p,lam,kind,[[pairs[i] for i in H] for H in (F,G)],rows,flush=True);return True
 inc=[[i for i,e in enumerate(pairs) if v in e] for v in range(n)]
 for trial in range(N):
  kind=trial%4
  if kind==0:
   v=rng.randrange(n);F=rng.sample(inc[v],rng.choice([3,4]));G=rng.sample(inc[v],rng.choice([3,4]))
  elif kind==1:
   v=rng.randrange(n);u=rng.choice([j for j in range(n) if j//p!=v//p]);F=[pairs.index(tuple(sorted((u,v))))];G=rng.sample(sorted(set(inc[v]+inc[u])-set(F)),rng.choice([3,4]))
  elif kind==2:
   u=rng.randrange(n);vv=rng.sample([j for j in range(n) if j//p!=u//p],rng.choice([2,3]));F=[pairs.index(tuple(sorted((u,j)))) for j in vv];t=rng.choice([j for j in range(n) if all(j//p!=v//p for v in vv)] or [u]);G=[pairs.index(tuple(sorted((t,j)))) for j in vv];G=list(set(G)^set(rng.sample(inc[u],rng.choice([1,2]))))
   if len(G)>4 or len(G)<2:continue
  else:
   F=rng.sample(range(len(pairs)),rng.choice([3,4]));G=rng.sample(range(len(pairs)),rng.choice([3,4]))
  if test(F,G,kind):break
 print('RESULT',p,lam,'trials',trial+1,'best',best,'counts',sorted(counts.items(),key=str),'seconds',round(monotonic()-start,2),flush=True)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
