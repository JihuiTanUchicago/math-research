from pilot import *
from collections import Counter,defaultdict
from itertools import combinations,product
n=9;e=Exterior(n);ix={q:i for i,q in enumerate(e.pairs)};M=e.m

def blocks(n):
    for k in range((n-1)//2+1):
        yield 2*k+1,[(i,k+1+i) for i in range(k)],[(i+1,k+1+i) for i in range(k)],f'K{k}'
    for m in range(1,n//2+1):
        I=[(i,m+i) for i in range(m)]
        for pol in range(1<<m):
            C=[(i+1,m+i) for i in range(m-1)]+[(i,2*m-1) for i in range(m) if pol>>i&1]
            yield 2*m,I,C,f'R{m}:{pol}'
        C=[(i+1,m+i) for i in range(m-1)]
        yield 2*m,C,I,f'Inf{m}'
B=list(blocks(n));B.sort(key=lambda x:(x[0],x[3]))
def reps(n,i=0,off=0):
    if n==0:yield 0,0,();return
    for j in range(i,len(B)):
        k,A,D,name=B[j]
        if k>n:break
        a=sum(1<<ix[(1<<(x+off))|(1<<(y+off))] for x,y in A)
        d=sum(1<<ix[(1<<(x+off))|(1<<(y+off))] for x,y in D)
        for f,g,l in reps(n-k,j,off+k):yield a^f,d^g,(name,)+l

def rank(a):
    r=[0]*n
    for i in indices(a):
        x,y=list(indices(e.pairs[i]));r[x]^=1<<y;r[y]^=1<<x
    return len(columns_to_basis(r)[0])
def pairrank(a,d):return tuple(sorted(map(rank,(a,d,a^d))))
def support_rank(vs):
    rows=[]
    for a in vs:
        r=[0]*n
        for i in indices(a):
            x,y=list(indices(e.pairs[i]));r[x]^=1<<y;r[y]^=1<<x
        rows+=r
    return len(columns_to_basis(rows)[0])

def main():
    hist=Counter(); high=Counter(); examples={};counts=Counter();maxdim=0
    for a,d,typ in reps(n):
        if not a or not d or a==d:continue
        ranks=pairrank(a,d)
        _,ker=columns_to_basis(e.wedge_cols(a)+e.wedge_cols(d));k=len(ker);hist[ranks,k]+=1
        if ranks[0]<4:continue
        # reduce mod the three trivial solutions
        b,_=columns_to_basis([a,d<<M,d^(a<<M)]);red=lambda x:reduce_bits(b,x)
        ks=list(columns_to_basis([red(x) for x in ker])[0].values());ks=[x for x,_ in ks];assert len(ks)==k-3
        counts['pencils min>=4']+=1;maxdim=max(maxdim,len(ks))
        if len(ks)>20:
            assert ranks==(4,4,4) and support_rank((a,d))==4
            counts['analytical 4D pair']+=1;continue
        counts['enumerated pencils']+=1
        sol=0;seen=False
        for i in range(1,1<<len(ks)):
            sol^=ks[(i&-i).bit_length()-1];g=sol&((1<<M)-1);h=sol>>M
            if len(columns_to_basis([a,d,g,h])[0])!=4:continue
            counts['rank4 relation reps']+=1;seen=True
            vals=[0]
            for v in (a,d,g,h):vals += [v^w for w in vals]
            rs=tuple(sorted(map(rank,vals[1:])));s=support_rank((a,d,g,h));high[rs[0],rs[-1],s]+=1
            assert rs[0]<=4 and s<=8
            if rs[0]>=4 and s==8:assert rs==(4,)*3+(8,)*12
            if (rs[0],rs[-1],s) not in examples:examples[rs[0],rs[-1],s]=(typ,a,d,g,h,rs)
        if seen:counts['pencils admit rank4 relation']+=1
    print('pencil count',sum(hist.values()),'rank and syzygy dimension histogram',sorted(hist.items()));print('counts',counts,'max quotient dim',maxdim);print('support rank spectra',sorted(high.items()));print('examples',examples)
def reduce_bits(b,x):
    for j,(v,w) in sorted(b.items(),reverse=True):
        if x>>j&1:x^=v
    return x
if __name__=='__main__':main()
