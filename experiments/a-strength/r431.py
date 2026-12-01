# r431.py (round 420): R064 normal form P = sigma(x+y) + s L + eps xy for P' = s(x+y), s,x,y in three groups.
# (1) check validity of random normal forms; (2) check that random valid P built from random monomials sharing with a or b
#     plus whole translates reduce to the normal form; (3) max rows over random normal forms.
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
exec(open('r410.py').read().split("best=0; bestc=None")[0].replace("K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]",""))
from collections import Counter
srt=lambda u,v: tuple(sorted((u,v)))
H=Counter(); bad=0
for it in range(TR):
    S,X,Y=random.sample(range(3),3)
    s,x,y=S*p+random.randrange(p),X*p+random.randrange(p),Y*p+random.randrange(p)
    A={srt(s,x),srt(s,y)}
    sig=random.sample([S*p+i for i in range(p) if S*p+i!=s],random.randint(0,3))
    L=random.sample([G*p+i for G in (X,Y) for i in range(p)],random.randint(0,4))
    P=set()
    for sp in sig: P^={srt(sp,x),srt(sp,y)}
    for l in L:
        m=srt(s,l)
        if m in A: continue
        P^={m}
    if random.random()<0.5: P^={srt(x,y)}
    if random.random()<0.3:
        f=random.randrange(1,p); P^={tuple(sorted(tr(v,f) for v in m)) for m in A}; P^={tuple(sorted(tr(v,p-f) for v in m)) for m in A}
    if not P: continue
    if not valid(A,P): bad+=1; continue
    H[rows_of(A,P)]+=1
print('p',p,'lambda',lam,TR,'random normal forms: invalid',bad,'| rows histogram',dict(sorted(H.items())))
