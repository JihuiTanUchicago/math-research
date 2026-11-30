# Reproduction of the exact projected-fiber and witness checks.
from pilot import *
from itertools import product, combinations
from collections import Counter
from functools import reduce
from operator import xor

def make(p,pure=(1,3),E=None):
    C=[(a,b,(a+b)%p,(a+2*b)%p) for a,b in product(range(p),repeat=2)]
    def pair(c,i,j):return (1<<(i*p+c[i]))|(1<<(j*p+c[j]))
    F=[{pair(c,i,j) for i,j in combinations(range(4),2)} for c in C]
    U=[{pair(c,0,1)} for c in C];V=[{pair(c,2,3)} for c in C]
    P=[{(1<<(i*p+a))|(1<<(i*p+b))} for i in pure for a,b in combinations(range(p),2)]
    S=F+U+V+P
    if E is not None:S.append(E)
    Q={sum(1<<(i*p+c[i]) for i in range(4)) for c in C}
    return C,S,Q

def classify(p=3,pure=(1,3)):
    C,S,Q=make(p,pure);N=p*p;m=len(S);e=Exterior(4*p)
    ij=list(combinations(range(m),2));idx={t:k for k,t in enumerate(ij)}
    cols=[e.enc(mul(S[i],S[j])) for i,j in ij];basis,ker=columns_to_basis(cols)
    h=solve(basis,e.enc(Q));assert h is not None
    U=[(1<<a)|(1<<(N+a)) for a in range(N)];V=[(1<<a)|(1<<(2*N+a)) for a in range(N)]
    pcs=[0]*len(ij)
    for i,a in enumerate(U):
        for j,b in enumerate(V):
            for x in indices(a):
                for y in indices(b):
                    if x!=y:pcs[idx[tuple(sorted((x,y)))]]^=1<<(i*N+j)
    def projection(h):return reduce(xor,(pcs[i] for i in indices(h)),0)
    diag=sum(1<<(i*N+i) for i in range(N))
    assert projection(h)==diag and all(projection(k)==0 for k in ker)
    rb={j:(v,projection(w)) for j,(v,w) in basis.items()};order=sorted(rb,reverse=True)
    def red(v):
        z=0
        for j in order:
            if v>>j&1:a,b=rb[j];v^=a;z^=b
        return v,z
    pairs=[(1<<a)|(1<<(2*p+b)) for a,b in product(range(p),repeat=2)]
    table=[[red(e.enc(mul({q},s))) for s in S] for q in pairs]
    stats=Counter();classes=Counter();hard=[];maxdim=0
    for E in range(1,1<<N):
        r=[0]*m;pr=[0]*m
        for k in indices(E):
            for j,(a,b) in enumerate(table[k]):r[j]^=a;pr[j]^=b
        _,vker=columns_to_basis(r)
        pcols=[reduce(xor,(pr[j] for j in indices(v)),0) for v in vker]
        pb,_=columns_to_basis(pcols);d=len(pb);maxdim=max(maxdim,d)
        erank=len(columns_to_basis([(E>>(i*p))&((1<<p)-1) for i in range(p)])[0])
        assert d<=16
        vals=[diag]
        for a,b in pb.values():vals += [z^a for z in vals]
        ranks=[len(columns_to_basis([(z>>(i*N))&((1<<N)-1) for i in range(N)])[0]) for z in vals]
        low=min(ranks);stats[d,low]+=1;classes[erank,d,low]+=1
        if low<N:hard.append(E)
    print('p',p,'pure',pure,'directions',(1<<N)-1,'max projected dimension',maxdim,'distribution',sorted(stats.items()))
    print('rank classes',sorted(classes.items()))
    print('not certified exact',len(hard),'masks',hard if len(hard)<100 else 'omitted')

def exact(p,es,pure=(1,3)):
    C,S,Q=make(p,pure,es);N=p*p;m=len(S);e=Exterior(4*p)
    ij=list(combinations(range(m),2));idx={t:k for k,t in enumerate(ij)}
    cols=[e.enc(mul(S[i],S[j])) for i,j in ij];b,ker=columns_to_basis(cols)
    h=solve(b,e.enc(Q));assert h is not None
    U=[(1<<a)|(1<<(N+a)) for a in range(N)];V=[(1<<a)|(1<<(2*N+a)) for a in range(N)]
    checks=[]
    for a in U:
        for d in V:
            checks.append(sum(1<<idx[tuple(sorted((i,j)))] for i in indices(a) for j in indices(d) if i!=j))
    diag=sum(1<<(a*N+a) for a in range(N))
    def project(x):return sum(((x&c).bit_count()%2)<<i for i,c in enumerate(checks))
    offset=project(h);pb,_=columns_to_basis([project(k) for k in ker]);assert len(pb)<=15
    vs=[offset]
    for x,w in pb.values():vs += [v^x for v in vs]
    ranks=Counter(len(columns_to_basis([(v>>(i*N))&((1<<N)-1) for i in range(N)])[0]) for v in vs)
    W=S[:N];out=mul(set.union(*S[N:2*N]),set.union(*S[2*N:3*N]));num=1
    while len(W)>=2:
        a,d,*W=W;R=set()
        for v in W:R^=v
        out^=mul(a^R,d^R);num+=1
    assert out==Q and num==(N+1)//2
    print('p',p,'E',sorted(es),'dim',m,'kernel',len(ker),'projected dim',len(pb),'ranks',dict(ranks),'bounds',((min(ranks)+1)//2,num))

def witness():
    p=3;e=Exterior(12);C,_,Q=make(p);ix={x:i for i,x in enumerate(e.pairs)}
    ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
    out=set()
    for a,b in zip(ff[::2],ff[1::2]):out^=mul(e.decode2(a),e.decode2(b))
    assert out==Q and len(columns_to_basis(ff)[0])==8
    print('R034 verified',ff,'support rank',8)
    F=[{(1<<(i*p+c[i]))|(1<<(j*p+c[j])) for i,j in combinations(range(4),2)} for c in C]
    enc=lambda s:sum(1<<ix[x] for x in s)
    for i,j,k,l in [(0,1,2,3),(0,2,1,3),(0,3,1,2)]:
        vals=[]
        for P in combinations(range(4),2):
            S=F+[{(1<<(a*p+u))|(1<<(b*p+v))} for a,b in [(i,j),(k,l)] for u,v in product(range(p),repeat=2)]+[{(1<<(a*p+u))|(1<<(a*p+v))} for a in P for u,v in combinations(range(p),2)]
            ss=list(map(enc,S));assert len(columns_to_basis(ss)[0])==33
            vals.append(len(columns_to_basis(ss+ff)[0])-33)
        print('partition',i+1,j+1,'deviation dims',vals)
    vec=[0]*256
    for i in range(1,256):
        bit=i&-i;vec[i]=vec[i^bit]^ff[bit.bit_length()-1]
    hist=Counter();zero_pairs=0;reducing=0
    for a in range(1,256):
        cols=[e.enc(mul(e.decode2(vec[a]),e.decode2(v))) for v in ff]
        _,ker=columns_to_basis(cols);hist[len(ker)]+=1
        for b in ker:
            sym=sum(((a>>i)&1)*((b>>(i^1))&1) for i in range(8))%2
            if sym:reducing+=1
        zero_pairs+=(1<<len(ker))-2
    print('annihilator intersection dimension histogram',sorted(hist.items()),'ordered independent zero-product pairs',zero_pairs,'reducing basis vectors',reducing)
    assert hist=={1:255} and reducing==0

if __name__=='__main__':
    for pure in ((1,3),(0,2),(0,1)):classify(3,pure)
    for p in (3,5):
        for E in ({1|(1<<(2*p))},{1|(1<<(2*p)),2|(1<<(2*p+1))},{1|(1<<(2*p)),1|(1<<(2*p+1))}):exact(p,E)
    witness()
