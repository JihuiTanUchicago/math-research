from pilot import *
from collections import Counter
from itertools import combinations,product
from time import monotonic

E=Exterior(12)
ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
U=[0]*256
for i in range(1,256):
    b=i&-i;U[i]=U[i^b]^ff[b.bit_length()-1]
Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
uv=list(combinations(range(8),2))
m8=masks(12,8);m10=masks(12,10)
ix8={x:i for i,x in enumerate(m8)};ix10={x:i for i,x in enumerate(m10)}
q8=[sum(1<<ix8[x] for x in mul(Q,mul(E.decode2(ff[i]),E.decode2(ff[j])))) for i,j in uv]
mat=[]
for z in q8:
    cols=[sum(1<<ix10[x] for x in mul({m8[i] for i in indices(z)},{v})) for v in E.pairs]
    mat.append(sum(v<<(66*j) for j,v in enumerate(cols)))
def matrix(a,b):
    z=mm=0
    for k,(i,j) in enumerate(uv):
        if (((a>>i)&(b>>j))^((a>>j)&(b>>i)))&1:
            z^=q8[k];mm^=mat[k]
    _,ker=columns_to_basis([(mm>>(66*j))&((1<<66)-1) for j in range(66)])
    return z,ker
hist=Counter();surv=[];zeros=[];cnt=0
for a in range(1,256):
    for b in range(a+1,256):
        if a^b<b:continue
        cnt+=1;z,ker=matrix(a,b)
        hist[len(ker)]+=1
        if not z:zeros.append((a,b))
        if len(ker)>=6:surv.append((a,b,len(ker)))
print('planes',cnt,'ann(QAB) dims',sorted(hist.items()),'zero products',len(zeros),'survive',len(surv),flush=True)
start=monotonic();hist2=Counter();remaining=[];rankhist=Counter()
q=E.enc(Q)
for a,b,d in surv:
    _,ker=matrix(a,b)
    assert len(ker)==d
    cols=[];ij=list(combinations(range(d),2))
    for i in range(d):
        w=E.wedge_cols(ker[i])
        for j in range(i+1,d):
            z=0
            for l in indices(ker[j]):z^=w[l]
            cols.append(z)
    base,k2=columns_to_basis(cols);sol=solve(base,q)
    if sol is None:hist2[d,'not in image']+=1;continue
    if len(k2)<=12:
        vs=[sol]
        for k in k2:vs += [v^k for v in vs]
        rmin=d
        for v in vs:
            rows=[0]*d
            for k in indices(v):
                i,j=ij[k];rows[i]^=1<<j;rows[j]^=1<<i
            rmin=min(rmin,len(columns_to_basis(rows)[0]))
            if rmin<=6:break
        rankhist[d,rmin]+=1
        if rmin>6:hist2[d,'rank excluded']+=1;continue
    hist2[d,'remaining']+=1;remaining.append((a,b,d,len(k2)))
print('image/rank filters',sorted(hist2.items()),'remaining',len(remaining),'rankhist',sorted(rankhist.items()),'seconds',monotonic()-start,flush=True)
print('remaining examples',remaining[:30],flush=True)
assert cnt==10795 and len(surv)==7471 and remaining==[(1,2,46,659)]
