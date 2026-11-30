# r329b.py: read a model of r329 instance, verify by exterior multiplication, print witness as bitmasks (owner's convention)
import sys
from itertools import combinations
ARGV329B=sys.argv[1:]
fam,n,t,outf=ARGV329B[0],int(ARGV329B[1]),int(ARGV329B[2]),ARGV329B[3]
pairs=list(combinations(range(n),2)); m=len(pairs)
val={}
for line in open(outf):
    if line.startswith('v'):
        bits=line.split()[1]
        for i,ch in enumerate(bits): val[i+1]=(ch=='1')
def mul(a,b):
    out=set()
    for u in a:
        for v in b:
            if not set(u)&set(v):
                out^={frozenset(u+v)}
    return out
def xor_planes(n): return {frozenset(s) for s in combinations(range(n),4) if s[0]^s[1]^s[2]^s[3]==0}
def cyclic_ap(n):
    Q=set()
    for a in range(n):
        for d in range(1,n):
            s=frozenset((a+i*d)%n for i in range(4))
            if len(s)==4: Q.add(s)
    return Q
Q={'xor':xor_planes,'ap':cyclic_ap}[fam](n)
acc=set(); wit=[]
for k in range(t):
    A=[pairs[i] for i in range(m) if val[k*m+i+1]]
    B=[pairs[i] for i in range(m) if val[t*m+k*m+i+1]]
    acc^=mul(A,B)
    wit.append((sum(1<<i for i in range(m) if val[k*m+i+1]),sum(1<<i for i in range(m) if val[t*m+k*m+i+1])))
    print('A%d ='%(k+1),' + '.join('x%dx%d'%p for p in A)); print('B%d ='%(k+1),' + '.join('x%dx%d'%p for p in B))
assert acc==Q
print(fam,n,'VERIFIED sigma <=',t,'witness (bit i = i-th pair in lexicographic order):',wit)
