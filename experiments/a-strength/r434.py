# r434.py (round 426): audit of R065 (P = sigma(x+y), 2<=|sigma|<=p-2: rows <= 1) and R066 (P = sL + eps xy: rows <= 2),
# and data for the mixed case (sigma and L nonempty).
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
exec(open('r410.py').read().split("best=0; bestc=None")[0].replace("K1,K2,T=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); random.seed(int(sys.argv[6])); sys.argv=sys.argv[:3]",""))
from collections import Counter
srt=lambda u,v: tuple(sorted((u,v)))
H=Counter()
for it in range(TR):
    S,X,Y=random.sample(range(3),3)
    s,x,y=S*p+random.randrange(p),X*p+random.randrange(p),Y*p+random.randrange(p)
    A={srt(s,x),srt(s,y)}
    kind=random.choice(['R065','R066','mixed'])
    others=[S*p+i for i in range(p) if S*p+i!=s]
    Lpool=[G*p+i for G in (X,Y) for i in range(p) if G*p+i not in (x,y)]
    sig=random.sample(others,random.randint(2,min(p-2,6))) if kind=='R065' else ([] if kind=='R066' else random.sample(others,random.randint(1,3)))
    L=[] if kind=='R065' else random.sample(Lpool,random.randint(1,5))
    eps=0 if kind=='R065' else random.randint(0,1)
    P=set()
    for sp in sig: P^={srt(sp,x),srt(sp,y)}
    for l in L: P^={srt(s,l)}
    if eps: P^={srt(x,y)}
    if not P or not valid(A,P): H[(kind,'invalid')]+=1; continue
    H[(kind,rows_of(A,P))]+=1
print('p',p,'lambda',lam,dict(sorted(H.items(),key=str)),flush=True)
