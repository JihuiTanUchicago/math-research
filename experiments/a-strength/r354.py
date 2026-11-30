# r354.py: point sets P in Z_p^2 with i+j injective and few lines in the directions i, j, i+2j (lower bound for problem (star)).
# Construction: Katz-Tao sums-differences example {0,1,3}^2 minus the diagonal, mapped by (a,b) -> (i,j) = (-2a, a+b),
# digitwise in base 7.  Then i = -2a, j = a+b, i+2j = 2b take 3^k values and i+j = b-a takes 6^k values.
from itertools import product
KT=[(0,1),(0,3),(1,0),(1,3),(3,0),(3,1)]
def build(k):
    P=[]
    for digs in product(KT,repeat=k):
        a=sum(d[0]*7**t for t,d in enumerate(digs)); b=sum(d[1]*7**t for t,d in enumerate(digs))
        P.append((-2*a,a+b))
    return P
def first_prime_above(n):
    m=n+1
    while any(m%q==0 for q in range(2,int(m**0.5)+1)): m+=1
    return m
for k in (1,2,3,4):
    P=build(k); p=first_prime_above(7**k)
    pi=[len({f(i,j)%p for i,j in P}) for f in (lambda i,j:i, lambda i,j:j, lambda i,j:i+2*j, lambda i,j:i+j)]
    print('k',k,'p',p,'|P|',len(P),'lines in directions i, j, i+2j:',pi[:3],'distinct i+j:',pi[3],'-> min(star) >= p*|P|/max =',p*len(P)//max(pi[:3]),' (p^2 =',p*p,')')
