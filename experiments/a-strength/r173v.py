# independent check of Theorem F: own polynomial arithmetic (dict-free: sets of frozensets of variable names)
import re
def parse(s):
    P=set()
    for term in s.replace(' ','').split('+'):
        vs=frozenset(re.findall(r'a|x\d\d|u\d',term)); assert ''.join(sorted(vs))==''.join(sorted(re.findall(r'a|x\d\d|u\d',term)))
        P^={vs}
    return P
def mul(P,Q):
    R=set()
    for p in P:
        for q in Q:
            if not (p&q): R^={p|q}
    return R
def add(P,Q): return P^Q
pairs=[('u1 + u2','u0u1','x01 + x02 + x35','x02u0 + x12u1 + x25u5'),
       ('u0 + u3','u0u3 + u0u4','x34','x03u0 + x14u1 + x34u3 + x34u4 + x45u5 + x35u5'),
       ('u1 + u5','u0u1 + u3u5 + u4u5','x45 + x14','x45u0 + x35u0 + x14u3 + x14u4 + x25u5')]
E={'x01':(0,1),'x12':(1,2),'x02':(0,2),'x34':(3,4),'x45':(4,5),'x35':(3,5),'x03':(0,3),'x14':(1,4),'x25':(2,5)}
T={frozenset({x,'u%d'%v,'u%d'%w}) for x,(v,w) in E.items()}
A={frozenset({'a'})}
tot=set(); Lsum=set(); Ssum=set()
for l,Aq,m,Bq in pairs:
    l,Aq,m,Bq=map(parse,(l,Aq,m,Bq))
    tot=add(tot,mul(add(mul(A,l),Aq),add(mul(A,m),Bq)))
    Lsum=add(Lsum,add(mul(l,Bq),mul(m,Aq))); prod=mul(Aq,Bq); Ssum=add(Ssum,prod)
    print('A_i B_i has',len(prod),'monomials')
print('a*T == sum of 3 pairs:',tot==mul(A,T),'| (L) sum l B + m A == T:',Lsum==T,'| (S) sum A B == 0:',not Ssum)
