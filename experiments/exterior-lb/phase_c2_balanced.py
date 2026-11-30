from pilot import columns_to_basis,solve,indices
from itertools import product
from random import Random
from time import monotonic
p=3;N=p**4;parts=[(0,1,2,3),(0,2,1,3),(0,3,1,2)]
def enc(x):
    a,b,c,d=x;return ((a*p+b)*p+c)*p+d
q=sum(1<<enc((a,b,(a+b)%p,(a+2*b)%p)) for a,b in product(range(p),repeat=2))
tables=[]
for part in parts:
    table=[]
    for i in range(p*p):
        row=[]
        for j in range(p*p):
            x=[0]*4
            for a,b in zip(part,(i//p,i%p,j//p,j%p)):x[a]=b
            row.append(1<<enc(x))
        table.append(row)
    tables.append(table)
r=Random(20261130)
for profile in [(2,2,2),(3,2,2),(3,3,2),(4,2,2),(4,3,1)]:
    now=monotonic();tries=10000;types=[j for j,k in enumerate(profile) for _ in range(k)]
    for it in range(tries):
        As=[r.randrange(1,1<<(p*p)) for _ in types];cols=[]
        for j,A in zip(types,As):
            c=[0]*(p*p)
            for i in indices(A):
                for k,v in enumerate(tables[j][i]):c[k]^=v
            cols+=c
        sol=solve(columns_to_basis(cols)[0],q)
        if sol is not None:
            Bs=[(sol>>(k*p*p))&((1<<(p*p))-1) for k in range(len(types))];qq=0
            for j,A,B in zip(types,As,Bs):
                for a in indices(A):
                    for b in indices(B):qq^=tables[j][a][b]
            assert qq==q
            print('FOUND',profile,it+1,list(zip(types,As,Bs)),round(monotonic()-now,3),flush=True);break
    else: print('NOT FOUND',profile,tries,round(monotonic()-now,3),flush=True)
