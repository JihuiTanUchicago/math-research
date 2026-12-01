# r443.py (round 441): mixed normal form sigma(x+y)+sL+eps xy (sigma, L nonempty): dimension of the full yzw-span
# (combinations with vanishing non-yzw part, all groups) and number of yzw unit vectors in it (any yzw class, not only rows).
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
src=open('r423.py').read().split("random.seed(1)")[0]
exec(src)
from collections import Counter
srt=lambda u,v: tuple(sorted((u,v)))
def span(P_list):
    gens=[]
    for P in P_list:
        for t in range(n):
            v=set()
            for m in P:
                if t not in m: v^={canon((t,)+m)}
            if v: gens.append(v)
    allc=sorted({c for g in gens for c in g},key=lambda c:(isyzw(c),c))
    pos={c:i for i,c in enumerate(reversed(allc))}; ny=sum(1 for c in allc if isyzw(c))
    B=[]
    for g in gens:
        x=0
        for c in g: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    Y=[b for b in B if b.bit_length()<=ny]
    # units: yzw classes c with e_c in span(Y)
    def red2(v):
        for b in Y: v=min(v,v^b)
        return v
    units=sum(1 for i in range(ny) if red2(1<<i)==0)
    return len(Y),units
H=Counter()
for it in range(TR):
    S,X,Yg=random.sample(range(3),3)
    s,x,y=S*p+random.randrange(p),X*p+random.randrange(p),Yg*p+random.randrange(p)
    sig=random.sample([S*p+i for i in range(p) if S*p+i!=s],random.randint(1,3))
    L=random.sample([G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)],random.randint(1,4))
    eps=random.randint(0,1)
    Pp=[srt(s,x),srt(s,y)]; P=set()
    for sp in sig: P^={srt(sp,x),srt(sp,y)}
    for l in L: P^={srt(s,l)}
    if eps: P^={srt(x,y)}
    d,u=span([Pp,list(P)])
    H[(d,u)]+=1
print('p',p,'lambda',lam,'(dim yzw span, number of yzw unit vectors) ->',dict(sorted(H.items())))
