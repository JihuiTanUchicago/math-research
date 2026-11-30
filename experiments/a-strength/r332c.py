# r332c.py: decode and verify a model of r332.  usage: python3 r332c.py p r1 r2 r3 out
import sys
from itertools import product
ARGV332C=sys.argv[1:]
p,r1,r2,r3,outf=int(ARGV332C[0]),int(ARGV332C[1]),int(ARGV332C[2]),int(ARGV332C[3]),ARGV332C[4]
bits=[l.split()[1] for l in open(outf) if l.startswith('v')][0]
pairings=[((0,1),(2,3))]*r1+[((0,2),(1,3))]*r2+[((0,3),(1,2))]*r3
keys=list(product(range(p),repeat=2)); n=len(pairings); m=p*p
F=[{k:bits[i*m+j]=='1' for j,k in enumerate(keys)} for i in range(n)]
G=[{k:bits[n*m+i*m+j]=='1' for j,k in enumerate(keys)} for i in range(n)]
ok=True
for pt in product(range(p),repeat=4):
    a,b,c,d=pt; v=0
    for k,(P,R) in enumerate(pairings): v^=F[k][(pt[P[0]],pt[P[1]])]&G[k][(pt[R[0]],pt[R[1]])]
    ok&=(v==(1 if (c==(a+b)%p and d==(a+2*b)%p) else 0))
print('verified' if ok else 'MISMATCH')
names='xyzw'
for k,(P,R) in enumerate(pairings):
    print('(',' + '.join('%s%d%s%d'%(names[P[0]],i,names[P[1]],j) for (i,j) in keys if F[k][(i,j)]),') * (',' + '.join('%s%d%s%d'%(names[R[0]],i,names[R[1]],j) for (i,j) in keys if G[k][(i,j)]),')')
