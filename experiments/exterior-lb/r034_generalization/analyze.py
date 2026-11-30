import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from pilot import *
from itertools import combinations, permutations,product
from collections import Counter
p=3
nm=lambda i:'xyzw'[i//p]+str(i%p)
ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
E=Exterior(12);f=[E.decode2(v) for v in ff]
Q={sum(1<<(p*i+v) for i,v in enumerate((a,b,(a+b)%p,(a+2*b)%p))) for a,b in product(range(p),repeat=2)}
def sm(fs):
 out=set()
 for A,B in zip(fs[::2],fs[1::2]):out^=mul(A,B)
 return out
def transform(fs,perm):return [{sum(1<<perm[i] for i in indices(v)) for v in F} for F in fs]
def lift(fs):
 out=set()
 for A,B in zip(fs[::2],fs[1::2]):
  for a,b in product(A,B):
   if a!=b:out^={tuple(sorted((a,b)))}
 return out
def pretty(S):return ' + '.join(''.join(nm(i) for i in indices(m)) for m in sorted(S)) or '0'
assert sm(f)==Q
print('original verified',len(Q),'terms')
for j,F in enumerate(f):print(('A' if j%2==0 else 'B')+str(j//2+1),pretty(F),'blocks',sorted(Counter(''.join('xyzw'[i//p] for i in indices(v)) for v in F).items()))
C=[mul(A,B) for A,B in zip(f[::2],f[1::2])]
for i,c in enumerate(C): print('product',i+1,'multidegrees',sorted(Counter(tuple(sum(1 for j in indices(v) if j//3==g) for g in range(4)) for v in c).items()))
for a,b in product(range(3),repeat=2):
 sh=(a,b,(a+b)%3,(a+2*b)%3);perm=[(i//3)*3+(i%3+sh[i//3])%3 for i in range(12)]
 g=transform(f,perm)
 if lift(f)==lift(g):print('lift translation stabilizer',a,b)
 if sm(g[:2])==C[0]:print('correction translation stabilizer',a,b)
sh=(0,-1,-1,-2);perm=[(i//3)*3+(i%3+sh[i//3])%3 for i in range(12)]
assert transform(f[2:4],perm)==f[4:6] and transform(f[4:6],perm)==f[6:8] and transform(f[6:8],perm)==f[2:4]
print('last three products exact orbit (0,-1)')
perm=[3+i for i in range(3)]+[i for i in range(3)]+[6+i for i in range(3)]+[9+(2*i)%3 for i in range(3)]
g=transform(f,perm);assert sm(g)==Q and lift(g)!=lift(f)
print('symmetry-generated alternate, distinct lift (not the unarchived second original)')
for j,F in enumerate(g):print(('A' if j%2==0 else 'B')+str(j//2+1),pretty(F))
