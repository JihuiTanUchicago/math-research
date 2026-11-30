# r335b.py: checks on the owner's statements about the R034 witness (PHASE_C_04: masks, support rank 8, LB18 annihilator test)
from itertools import combinations
p=3; n=12
pairs=list(combinations(range(n),2)); m=len(pairs)
quads=list(combinations(range(n),4)); qix={q:i for i,q in enumerate(quads)}
masks=[(13918220,818701580),(35184506306580,9077567999967512),(2199291691032,2305843558969770508),(9126805516,576460769483818004)]
def mul(A,B):
    acc=0
    for i in range(m):
        if A>>i&1:
            for j in range(m):
                if B>>j&1 and not set(pairs[i])&set(pairs[j]): acc^=1<<qix[tuple(sorted(pairs[i]+pairs[j]))]
    return acc
Q=0
for a in range(p):
    for b in range(p): Q^=1<<qix[(a,p+b,2*p+(a+b)%p,3*p+(a+2*b)%p)]
acc=0
for A,B in masks: acc^=mul(A,B)
print('masks multiply to Q_3:',acc==Q)
# compare with my witness file
bits=[l.split()[1] for l in open('sat/r332d_3_4.out') if l.startswith('v')][0]
mine=[(sum(1<<i for i in range(m) if bits[k*m+i]=='1'),sum(1<<i for i in range(m) if bits[4*m+k*m+i]=='1')) for k in range(4)]
print('same as r332 witness:',mine==masks)
U=[x for ab in masks for x in ab]
def rank(vs):
    b=[]
    for v in vs:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
print('support rank:',rank(U))
prod={}
for i in range(8):
    for j in range(8): prod[(i,j)]=mul(U[i],U[j])
bad=0
for c in range(1,256):
    # kernel of B -> A*B on U, A = sum c_i U_i
    cols=[]
    for j in range(8):
        v=0
        for i in range(8):
            if c>>i&1: v^=prod[(i,j)]
        cols.append(v)
    kerdim=8-rank(cols)
    if kerdim!=1: bad+=1
print('nonzero A in U with dim ker(B -> AB on U) != 1:',bad,'of 255')
