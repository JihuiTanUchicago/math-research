from pilot import masks, mul, indices, columns_to_basis, solve
from itertools import product, permutations
from collections import Counter
from pathlib import Path
P=Path(__file__).parent
pairs=masks(9,2); triples=masks(9,3);ix={x:i for i,x in enumerate(triples)}
def enc(x):return sum(1<<ix[v] for v in x)
def dec2(v):return {pairs[i] for i in indices(v)}
def dec1(v):return {1<<i for i in indices(v)}
T=[{(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)) for b in range(3)} for a in range(3)]
counts=Counter()
for line in (P/'slice0_candidates.txt').read_text().splitlines():
    vals=list(map(int,line.split())); B=list(map(dec2,vals[:3]));L=[vals[3:6],vals[6:9],vals[9:12]]
    assert len(columns_to_basis(vals[:3])[0])==3
    for a in range(3):
        cols=[enc(mul(dec1(l),b)) for l in L[a] for b in B]
        good=solve(columns_to_basis(cols)[0],enc(T[a])) is not None
        counts[a,good]+=1
        if a==0: assert good
        if a==1: assert not good
print('independent full L_a B membership tests:',sorted(counts.items()))
C={(a,b,(a+b)%3,(a+2*b)%3) for a,b in product(range(3),repeat=2)}
assert all(any({tuple(s[i]*c[p[i]]%3 for i in range(4)) for c in C}==C for s in product((1,2),repeat=4)) for p in permutations(range(4)))
print('code coordinate permutations realized:',24)
from pilot import Exterior
E=Exterior(12)
F=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
for g in range(4):
    kill=7<<(3*g);mask=sum(1<<i for i,q in enumerate(E.pairs) if not q&kill); f=[x&mask for x in F]
    rows=[0]*66
    for a,b in zip(f[::2],f[1::2]):
        for i in indices(a): rows[i]^=b
        for i in indices(b): rows[i]^=a
    print('R034 delete group',g+1,'factor projection dimension',len(columns_to_basis(f)[0]),'pure lift rank',len(columns_to_basis(rows)[0]))
