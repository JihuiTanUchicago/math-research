from itertools import combinations
from random import Random
from math import comb
from time import monotonic

def masks(n,k): return [sum(1<<i for i in s) for s in combinations(range(n),k)]
def mul(a,b):
    out=set()
    for u in a:
        for v in b:
            if not u&v:
                z=u|v
                if z in out: out.remove(z)
                else: out.add(z)
    return out

def gamma_height(n,Q):
    dp=[set() for _ in range(n//4+1)];dp[0]={0}
    for q in sorted(Q):
        for k in range(len(dp)-1,0,-1):
            dp[k]^={u|q for u in dp[k-1] if not u&q}
    return max(i for i,v in enumerate(dp) if v)

def columns_to_basis(cols):
    basis={};ker=[]
    for i,c in enumerate(cols):
        v=1<<i
        while c:
            j=c.bit_length()-1
            if j not in basis:
                basis[j]=(c,v);break
            d,w=basis[j];c^=d;v^=w
        else: ker.append(v)
    return basis,ker

def solve(basis,q):
    v=0
    while q:
        j=q.bit_length()-1
        if j not in basis:return None
        d,w=basis[j];q^=d;v^=w
    return v

def indices(v):
    while v:
        bit=v&-v;yield bit.bit_length()-1;v^=bit

class Exterior:
    def __init__(self,n):
        self.n=n; self.pairs=masks(n,2); self.quarts=masks(n,4);self.qix={x:i for i,x in enumerate(self.quarts)};self.six=masks(n,6);self.sixix={x:i for i,x in enumerate(self.six)}
        self.m=len(self.pairs)
        self.table=[[0 if a&b else 1<<self.qix[a|b] for b in self.pairs] for a in self.pairs]
    def enc(self,Q):return sum(1<<self.qix[x] for x in Q)
    def decode2(self,A):return {self.pairs[i] for i in indices(A)}
    def wedge_cols(self,A):
        cols=[0]*self.m
        for i in indices(A):
            for j,val in enumerate(self.table[i]):cols[j]^=val
        return cols
    def ann(self,Q):
        cols=[]
        for a in self.pairs:
            v=0
            for b in Q:
                if not a&b:v^=1<<self.sixix[a|b]
            cols.append(v)
        return columns_to_basis(cols)[1]
    def exact_one(self,Q,cap=16):
        ann=self.ann(Q);d=len(ann);q=self.enc(Q)
        if d>cap:return 'SKIPPED',d,0,None
        a=0;tested=0
        for i in range(1,1<<d):
            a^=ann[(i&-i).bit_length()-1];tested+=1
            b=solve(columns_to_basis(self.wedge_cols(a))[0],q)
            if b is not None:
                assert mul(self.decode2(a),self.decode2(b))==Q
                return 'YES',d,tested,(a,b)
        return 'NO',d,tested,None
    def find_two(self,Q,tries=3000):
        q=self.enc(Q);r=Random(3271+self.n)
        for i in range(tries):
            a=r.getrandbits(self.m);c=r.getrandbits(self.m)
            b_d=solve(columns_to_basis(self.wedge_cols(a)+self.wedge_cols(c))[0],q)
            if b_d is not None:
                b=b_d&((1<<self.m)-1);d=b_d>>self.m
                assert mul(self.decode2(a),self.decode2(b))^mul(self.decode2(c),self.decode2(d))==Q
                return (a,b,c,d),i+1
        return None,tries

def S4(n):return set(masks(n,4))
def xor_planes(n):return {sum(1<<i for i in s) for s in combinations(range(n),4) if s[0]^s[1]^s[2]^s[3]==0}
def cyclic_ap(n):
    return {sum(1<<i for i in s) for a in range(n) for d in range(1,n) if len(s:={(a+j*d)%n for j in range(4)})==4}

def verify_s4(n):
    A=set(masks(n,2));Q=S4(n)
    # Verify gamma_2(S2)=S4 directly (three partitions per quartic).
    G=set()
    for a,b in combinations(sorted(A),2):
        if not a&b:G^={a|b}
    assert G==Q
    # Compute alternating normal form by finding a symplectic pivot pair
    # in the current bivector and subtracting a decomposable summand.
    R=set(A);p=[]
    while R:
        u=min(R);i,j=list(indices(u))
        x={1<<i};y={1<<j}
        # A = x*y + residual, with residual avoiding i,j
        for z in range(n):
            if z in (i,j):continue
            if ((1<<j)|(1<<z)) in R:x.add(1<<z)
            if ((1<<i)|(1<<z)) in R:y.add(1<<z)
        P=mul(x,y);p.append(P);R^=P
        assert all(not z&u for z in R)
    assert len(p)==n//2
    # Use R011 constructive gamma_2 identity.
    result=set();pairs=[]
    while len(p)>=2:
        a,b,*p=p;rest=set()
        for pp in p:rest^=pp
        aa=a^rest;bb=b^rest
        pairs.append((aa,bb));result^=mul(aa,bb)
    assert result==Q
    assert len(pairs)==gamma_height(n,Q)==n//4
    return len(pairs)

if __name__=='__main__':
    for n in range(4,11):
        print('S4',n,'h_gamma=sigma=',verify_s4(n),flush=True)
    for f,ns in [(xor_planes,[7,8,9,10]),(cyclic_ap,[7,8,9,10])]:
        for n in ns:
            q=f(n);e=Exterior(n);h=gamma_height(n,q);d=len(e.ann(q));print(f.__name__,n,'terms',len(q),'h',h,'ann',d,flush=True)
            if h==1:
                v,d,c,w=e.exact_one(q);print('  exact one-product',v,'tested',c,'certificate',w,flush=True)
                if v=='YES':continue
            if h<=2 and n<=8:
                w,c=e.find_two(q);print('  two-product search', 'FOUND' if w else 'NOT FOUND', 'trials',c,'certificate',w,flush=True)
