from itertools import combinations
from collections import Counter
from all7 import bits, basis, mul, project
def extend(v):
    b=list(v)
    for i in range(9):
        if len(basis(b+[1<<i]))>len(b):b.append(1<<i)
    return b
def lin(x):return {1<<i for i in bits(x)}
def red_cols(T,F,G):
    v=lambda S:sum(1<<x for x in S)
    b=basis([v(mul({1<<i},P)) for i in range(9) for P in (F,G)])
    t=v(T)
    for p,w in sorted(b.items(),reverse=True):
        if t>>p&1:t^=w
    return not t
T=[{(1<<b)|(1<<(3+(a+b)%3))|(1<<(6+(a+2*b)%3)) for b in range(3)} for a in range(3)]
T.append(T[0]^T[1]^T[2]);hist=Counter()
for line in open('G-first3.txt'):
    x,y,z,u,v,g=map(int,line.split());B=extend([u,v]);F=mul(lin(u),lin(v));G=set()
    for i in bits(g):G^=mul(lin(B[i//7]),lin(B[2+i%7]))
    assert F and G and F!=G and not mul(F,G)
    ok=[]
    for i,s in enumerate((x,y,z,x^y^z)):
        a,b=s&511,s>>9
        ok.append(red_cols(project(T[i],a,b),project(F,a,b),project(G,a,b)))
    hist[tuple(ok)]+=1
print('independent first-three survivors:',dict(hist))
assert hist=={(True,True,True,False):36}
