from itertools import combinations,product
from pilot import mul,columns_to_basis,indices,solve
from random import Random

def normal_rank(rows):
    return len(columns_to_basis(rows)[0])

def rank_lift(m,h,ij):
    rows=[0]*m
    for k in indices(h):
        i,j=ij[k];rows[i]^=1<<j;rows[j]^=1<<i
    return normal_rank(rows)

def example(p):
    C=[(a,b,(a+b)%p,(a+2*b)%p) for a,b in product(range(p),repeat=2)]
    F=[{(1<<(i*p+c[i]))|(1<<(j*p+c[j])) for i,j in combinations(range(4),2)} for c in C]
    B={(1<<i)|(1<<(p+j)) for i,j in product(range(p),repeat=2)}
    D={(1<<(2*p+i))|(1<<(3*p+j)) for i,j in product(range(p),repeat=2)}
    Q={sum(1<<(i*p+c[i]) for i in range(4)) for c in C}
    n=len(C);S=F+[B,D];ij=list(combinations(range(n+2),2));ix={sum(1<<i for i in t):j for j,t in enumerate(combinations(range(4*p),4))}
    def enc(q):return sum(1<<ix[a] for a in q)
    cols=[enc(mul(S[i],S[j])) for i,j in ij];qb=enc(Q);idx={t:k for k,t in enumerate(ij)}
    assert normal_rank([sum(1<<a for a in s) for s in S])==n+2
    wcols=[c for c,(i,j) in zip(cols,ij) if j<n];assert normal_rank(wcols)==n*(n-1)//2
    b,ker=columns_to_basis(cols);assert len(ker)==2
    k1=sum(1<<idx[(i,n)] for i in range(n))^(1<<idx[(n,n+1)])
    k2=sum(1<<idx[(i,n+1)] for i in range(n))^(1<<idx[(n,n+1)])
    assert set(ker)|{ker[0]^ker[1]}=={k1,k2,k1^k2}
    h0=sum(1<<idx[(i,j)] for i,j in combinations(range(n),2))^(1<<idx[(n,n+1)])
    out=0
    for k in indices(h0):out^=cols[k]
    assert out==qb
    ranks=[rank_lift(n+2,h0^k,ij) for k in (0,k1,k2,k1^k2)]
    assert ranks==[n+1]*4
    print('p',p,'dim W',n,'dim S',n+2,'mu W rank',len(wcols),'mu S kernel dimension',len(ker),'four lift ranks',ranks,flush=True)
    FF=list(F);acc=mul(B,D);count=1
    while len(FF)>=2:
        a,b,*FF=FF;R=set()
        for f in FF:R^=f
        acc^=mul(a^R,b^R);count+=1
    assert acc==Q and count==(n+1)//2
    print('p',p,'verified product witness length',count,flush=True)

if __name__=='__main__':
    for p in (3,5,7):example(p)
    r=Random(20261130);checks=0
    for n in range(1,13):
        for _ in range(100):
            k=r.randrange(1,n+1);basis=[r.getrandbits(n) for _ in range(k)];rows=[]
            for i in range(n):
                x=0
                for v in basis:
                    if r.getrandbits(1):x^=v
                rows.append(x)
            rank=normal_rank(rows);d=sum((x>>i)&1 for i,x in enumerate(rows));e=sum(x.bit_count() for x in rows)-d
            assert rank*(d+2*e)>=d*d
            checks+=1
    print('diagonal-rank inequalities',checks,'passed')
