from pilot import masks, mul, xor_planes
from itertools import combinations
from random import Random

def gamma2(A):
    acc=set()
    for a,b in combinations(sorted(A),2):
        if not a&b:acc^={a|b}
    return acc

def rankpair_decomp(A):
    R=set(A);p=[]
    while R:
        u=min(R);i,j=[k for k in range(u.bit_length()) if u>>k&1]
        x={1<<i};y={1<<j}
        for k in range(max(R).bit_length()):
            if k in (i,j):continue
            if (1<<j|1<<k) in R:x.add(1<<k)
            if (1<<i|1<<k) in R:y.add(1<<k)
        P=mul(x,y);p.append(P);R^=P
        assert all(not z&u for z in R)
    return p

def allpair_decomp(p):
    # For square-zero elements p_i, represent sum_{i<j} p_i p_j.
    p=list(p);out=[]
    while len(p)>=2:
        a,b,*p=p;R=set()
        for z in p:R^=z
        out.append((a^R,b^R))
    return out

def make_xor_cert(n):
    groups={}
    for a,b in combinations(range(n),2):groups.setdefault(a^b,set()).add(1<<a|1<<b)
    s2=set(masks(n,2));cert=allpair_decomp(rankpair_decomp(s2))+allpair_decomp(groups.values())
    return cert,len(groups)

if __name__=='__main__':
    for n in range(4,33):
        cert,c=make_xor_cert(n);acc=set()
        for A,B in cert:acc^=mul(A,B)
        assert acc==xor_planes(n)
        assert len(cert)==n//4+c//2
        print('xor collision upper',n,'colors',c,'products',len(cert))
    r=Random(20261129)
    for n in range(4,11):
        for _ in range(30):
            c=r.randrange(1,9);groups=[set() for _ in range(c)]
            for a in masks(n,2):groups[r.randrange(c)].add(a)
            h={(i,j):r.randrange(2) for i in range(c) for j in range(i,c)}
            original=set();A=set()
            for i in range(c):
                if h[i,i]:original^=gamma2(groups[i]);A^=groups[i]
                for j in range(i+1,c):
                    if h[i,j]:original^=mul(groups[i],groups[j])
            transformed=gamma2(A)
            for i in range(c):
                for j in range(i+1,c):
                    if h[i,j]^(h[i,i]*h[j,j]):transformed^=mul(groups[i],groups[j])
            assert transformed==original
    print('general color-rule identity: 210/210 passed')
