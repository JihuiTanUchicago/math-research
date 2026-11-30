import itertools,random
def wedge(a,b):
    r=0;k=0
    for i in range(4):
        for j in range(i+1,4):
            if ((a>>i&1)&(b>>j&1))^((a>>j&1)&(b>>i&1)): r|=1<<k
            k+=1
    return r
W=[[wedge(a,b) for b in range(16)] for a in range(16)]
def rank(vs):
    piv={};r=0
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v;r+=1;break
    return r
# direct product: A = sum x_e a_e, B = sum x_e b_e in E; AB coefficient of x_e x_f (e<f) is a_e b_f + a_f b_e as element of L2(U) (u^2 = 0, commutative char 2 = wedge)
def AB_zero(ab): return all(W[ab[e][0]][ab[f][1]]^W[ab[f][0]][ab[e][1]]==0 for e in range(len(ab)) for f in range(e+1,len(ab)))
def classify(ab):
    vs=[v for p in ab for v in p]
    if rank(vs)<=2: return 'plane'
    if any(W[a][b] for a,b in ab): return 'EXCEPTION'
    for al,be in ((1,0),(0,1),(1,1)):
        if all((a==0 and b==0) or (al and be and a==b and a) or (al and not be and b==0) or (be and not al and a==0) for a,b in ab): return 'slice'
    return 'EXCEPTION'
import collections
c=collections.Counter()
for ab in itertools.product(itertools.product(range(16),repeat=2),repeat=2):
    if AB_zero(ab): c[classify(ab)]+=1
print('2 edges, exhaustive 65536 configurations: solutions by type',dict(c))
rng=random.Random(186); c=collections.Counter(); n=0
for _ in range(400000):
    k=rng.choice([3,4]); ab=[(rng.randrange(16),rng.randrange(16)) for _ in range(k)]
    if AB_zero(ab): c[classify(ab)]+=1; n+=1
print('3 and 4 edges, 400000 random configurations:',n,'solutions by type',dict(c))
# targeted: solutions with rank >= 3 exhaustively for 3 edges restricted to a_e ^ b_e = 0
c=collections.Counter()
par=[(a,b) for a in range(16) for b in range(16) if W[a][b]==0]
for ab in itertools.product(par,repeat=3):
    if rank([v for p in ab for v in p])>=3 and AB_zero(ab): c[classify(ab)]+=1
print('3 edges, all configurations with a_e ^ b_e = 0 and rank >= 3:',dict(c))
