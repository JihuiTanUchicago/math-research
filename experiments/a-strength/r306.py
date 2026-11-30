# Second-party checks for R011 (and the R010 mechanism), plain python over GF(2)
import itertools,random
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0: R^={a|b}
    return R
def gamma(Q,j):
    """j-th divided power of a sum of monomials: sum over j-subsets of pairwise disjoint monomials."""
    Q=sorted(Q); out=set()
    def rec(start,used,k):
        if k==0: out.__ixor__({used}); return
        for i in range(start,len(Q)):
            if Q[i]&used==0: rec(i+1,used|Q[i],k-1)
    rec(0,0,j); return out
def nullsp(cols):
    basis={}; null=[]
    for i,v in enumerate(cols):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; c^=basis[h][1]
            else: basis[h]=(v,c); break
        else: null.append(c)
    return null
def P(k): return [{(1<<(2*i))|(1<<(2*i+1))} for i in range(k)]
def g2A(k):
    p=P(k); Q=set()
    for i in range(k):
        for j in range(i+1,k): Q^=mul(p[i],p[j])
    return Q
# rank 8
Q8=g2A(4); n=8; q2=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]
m={}; enc=lambda s: sum(1<<m.setdefault(x,len(m)) for x in s)
null=nullsp([enc(mul(Q8,{q})) for q in q2])
Rs=[]
for c in range(1,1<<len(null)):
    code=0
    for k in range(len(null)):
        if c>>k&1: code^=null[k]
    Rs.append({q2[i] for i in range(len(q2)) if code>>i&1})
fact=sum(1 for R1,R2 in itertools.combinations(Rs,2) if mul(R1,R2)==Q8)
print('rank 8: monomials of Q',len(Q8),'| dim Ann_2(Q) =',len(null),'| factorizations Q = R R\' with R, R\' in Ann_2:',fact,'=> sigma != 1' if fact==0 else '')
print('rank 8: gamma_2(Q) nonzero:',len(gamma(Q8,2))>0,gamma(Q8,2))
p=P(4); print('rank 8 upper bound identity (2 products):',Q8==(mul(p[0]^p[2]^p[3],p[1]^p[2]^p[3])^mul(p[2],p[3])))
# rank 12
Q12=g2A(6); p=P(6); R=p[2]^p[3]^p[4]^p[5]; R2=p[4]^p[5]
print('rank 12: monomials',len(Q12),'| gamma_3(Q) nonzero:',len(gamma(Q12,3))>0,'| gamma_4(Q) nonzero:',len(gamma(Q12,4))>0)
print('rank 12 upper bound identity (3 products):',Q12==(mul(p[0]^R,p[1]^R)^mul(p[2]^R2,p[3]^R2)^mul(p[4],p[5])))
# rank 16: gamma_4
Q16=g2A(8); print('rank 16: gamma_4(Q) nonzero:',len(gamma(Q16,4))>0,'| gamma_5 nonzero:',len(gamma(Q16,5))>0)
# R010 mechanism on random instances: gamma_{t+1}(sum of t products) = 0
rnd=random.Random(306); n=12; q2=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]
rq=lambda: set(rnd.sample(q2,rnd.randint(3,6)))
bad=0
for _ in range(300):
    if gamma(mul(rq(),rq()),2): bad+=1
print('R010 mechanism, t = 1: gamma_2(A B) = 0 on 300 random products: violations',bad)
bad=0
for _ in range(100):
    if gamma(mul(rq(),rq())^mul(rq(),rq()),3): bad+=1
print('R010 mechanism, t = 2: gamma_3(A1 B1 + A2 B2) = 0 on 100 random instances: violations',bad)
