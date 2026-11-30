import sys,itertools,collections,random
exec(open('r247.py').read().split("\nif __name__=='__main__'")[0])
def crank(C):
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(c) for c in C],0); return len(C)-len(null)
def fodim(C):
    m=len(C); idx=[(i,j) for i in range(m) for j in range(i+1,m)]; monos={}
    enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    ok,null,_=solve_aff([enc(pm(C[i],C[j])) for i,j in idx],0)
    mixed=0
    for code in null:
        for k,(i,j) in enumerate(idx):
            if code>>k&1 and i<m//2<=j: mixed=1
    return len(null),mixed
rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
n=10; C5=[(i,(i+1)%5) for i in range(5)]
T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
K4=rd('r242_C5_k4.txt'); info=[]
for k in K4:
    C=forced(T0,n,list(k)); r=crank(C); d,mr=fo(C); info.append((k,C,r,d,mr))
print('C5 dim-4 killers by (rank of forced quadrics, FO solution dim, max rank of pi):')
for key,v in sorted(collections.Counter((r,d,mr) for _,_,r,d,mr in info).items()): print('  ',key,v)
ind=[x for x in info if x[2]==4]
print('independent forced quadrics:',len(ind),'| of these with a rank-4 pi:',sum(1 for x in ind if x[4]==4))
random.seed(249); bad=0; shift=lambda C: [{q<<10 for q in c} for c in C]
for _ in range(200):
    a,b=random.choice(ind),random.choice(ind); d,mixed=fodim(a[1]+shift(b[1]))
    if d!=a[3]+b[3] or mixed: bad+=1
print('2 C5 split, both independent: 200 random pairs, violations of block diagonality:',bad)
dep=[x for x in info if x[2]<4]; viol=0; extra=collections.Counter()
for _ in range(200):
    a,b=random.choice(dep),random.choice(info); d,mixed=fodim(a[1]+shift(b[1]))
    d1,d2=4-a[2],4-b[2]; pred=a[3]+b[3]+d1*4+d2*4-d1*d2
    extra[d-pred]+=1
print('degenerate case: actual FO dim minus predicted (dim1 + dim2 + 4 d1 + 4 d2 - d1 d2):',sorted(extra.items()))
