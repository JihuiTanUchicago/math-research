# r435.py (round 427): mixed normal form, targeted: sigma contains g^c s and L contains g^{-c} y (or g^{-c} x), the case
# where the L-edges couple t and t-c. Rows and Y-span dimension.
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
    cs=random.sample(range(1,p),random.randint(1,3))
    sig=[tr(s,c) for c in cs]
    L=set()
    for c in cs:
        if random.random()<0.7: L.add(tr(y,(p-c)%p))
        if random.random()<0.5: L.add(tr(x,(p-c)%p))
    L|=set(random.sample([G*p+i for G in (X,Y) for i in range(p)],random.randint(0,2)))
    L-={x,y}
    eps=random.randint(0,1)
    P=set()
    for sp in sig: P^={srt(sp,x),srt(sp,y)}
    for l in L: P^={srt(s,l)}
    if eps: P^={srt(x,y)}
    if not P or not valid(A,P): H['invalid']+=1; continue
    H[rows_of(A,P)]+=1
print('p',p,'lambda',lam,'targeted mixed normal forms:',dict(sorted(H.items(),key=str)),flush=True)
