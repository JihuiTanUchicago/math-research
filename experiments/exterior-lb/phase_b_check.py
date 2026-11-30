from pilot import masks,mul,indices,columns_to_basis,solve,cyclic_ap
from itertools import combinations
from random import Random
from collections import defaultdict

def gamma(n,Q,degree):
    dp=[set() for _ in range(n//degree+1)];dp[0]={0}
    for q in sorted(Q):
        for k in range(len(dp)-1,0,-1):
            dp[k]^={u|q for u in dp[k-1] if not u&q}
    return dp

def ideal_member(n,T,gens,deg):
    ix={u:i for i,u in enumerate(masks(n,deg))}
    encode=lambda Q:sum(1<<ix[u] for u in Q)
    cols=[]
    for ell,Q in gens:
        d=deg-4*ell
        if d<0:continue
        for m in masks(n,d):cols.append(encode(mul(Q,{m})))
    return solve(columns_to_basis(cols)[0],encode(T)) is not None

def pair_sum_member(n):
    cols=defaultdict(int);quarts=list(combinations(range(n),4));Q=cyclic_ap(n)
    for i,(a,b,c,d) in enumerate(quarts):
        for (u,v),(w,x) in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]:
            s,t=sorted(((u+v)%n,(w+x)%n));cols[s,t]^=1<<i
    target=sum(1<<i for i,q in enumerate(quarts) if sum(1<<j for j in q) in Q)
    return solve(columns_to_basis(list(cols.values()))[0],target) is not None

def random_form(r,n,k,prob):return {a for a in masks(n,k) if r.random()<prob}

if __name__=='__main__':
    r=Random(20261130)
    checks=0;zero=0;nonzero=0
    for t,n in [(1,7),(2,10),(2,11),(3,13)]:
        for rep in range(30):
            F=[random_form(r,n,2,.2) for _ in range(t)];G=[random_form(r,n,2,.2) for _ in range(t)]
            if rep%2==0:
                F=[F[0]]*t;G[-1]=set()
                for g in G[:-1]:G[-1]^=g
            Q0=set();T=set()
            for f,g in zip(F,G):
                a=random_form(r,n,1,.4);b=random_form(r,n,1,.4)
                Q0^=mul(f,g);T^=mul(a,g)^mul(b,f)
            qg=gamma(n,Q0,4);tg=gamma(n,T,3)
            for j in range(t+1,len(tg)):
                assert ideal_member(n,tg[j],[(ell,qg[ell]) for ell in range(j-t,len(qg))],3*j)
                checks+=1
                if Q0:nonzero+=1
                else:zero+=1
            assert max(i for i,s in enumerate(tg) if s)<=t+max(i for i,s in enumerate(qg) if s)
    print('planted decomposition ideal tests',checks,'passed; pure-zero',zero,'pure-nonzero',nonzero)
    for m in range(1,6):
        n=3*m+1;T={sum(1<<i for i in range(3*j+1,3*j+4)) for j in range(m)};Q={a|1 for a in T}
        assert max(i for i,s in enumerate(gamma(n,Q,4)) if s)==1
        assert max(i for i,s in enumerate(gamma(n,T,3)) if s)==m
        cert=set()
        for a in sorted(T):
            bit=a&-a;cert^=mul({1|bit},{a^bit})
        assert cert==Q
        print('common-factor example n',n,'h_gamma(Q)',1,'certified strength',m)
    for n in range(5,20,2):
        actual=pair_sum_member(n)
        assert actual==(n<9)
        print('AP pair-sum-color representation n',n,'exists',actual)
