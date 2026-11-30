# r332e.py: verify a model of r332d by exterior multiplication and print it.  usage: python3 r332e.py p t outfile
import sys
from itertools import combinations
ARGV332E=sys.argv[1:]
p,t,outf=int(ARGV332E[0]),int(ARGV332E[1]),ARGV332E[2]
n=4*p
Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)) for a in range(p) for b in range(p)}
pairs=list(combinations(range(n),2)); m=len(pairs)
bits=[l.split()[1] for l in open(outf) if l.startswith('v')][0]
nm=lambda i:'xyzw'[i//p]+str(i%p)
acc=set()
for k in range(t):
    A=[pairs[i] for i in range(m) if bits[k*m+i]=='1']; B=[pairs[i] for i in range(m) if bits[t*m+k*m+i]=='1']
    for u in A:
        for v in B:
            if not set(u)&set(v): acc^={frozenset(u+v)}
    print('A%d ='%(k+1),' + '.join(nm(i)+nm(j) for i,j in A)); print('B%d ='%(k+1),' + '.join(nm(i)+nm(j) for i,j in B))
print('VERIFIED sigma(Q_%d) <= %d'%(p,t) if acc==Q else 'MISMATCH')
