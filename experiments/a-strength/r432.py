# r432.py (round 423): normal form P' = s(x+y), P = sigma(x+y) (eps=0, L=0). For random sigma, compute the yzw-span of
# (a) Y-group combinations with zero non-yzw part, (b) X-group, (c) all generators; report dimensions and rows.
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
src=open('r423.py').read().split("random.seed(1)")[0]
exec(src)
from collections import Counter
srt=lambda u,v: tuple(sorted((u,v)))
def span_yzw(pairs_groups):
    gens=[]
    for (P,ts) in pairs_groups:
        for t in ts:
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
    return len(Y)
H=Counter()
for it in range(TR):
    S,X,Yg=random.sample(range(3),3)
    s,x,y=S*p+random.randrange(p),X*p+random.randrange(p),Yg*p+random.randrange(p)
    k=random.randint(1,4); sig=random.sample([S*p+i for i in range(p) if S*p+i!=s],k)
    Pp=[srt(s,x),srt(s,y)]; P=[]
    for sp in sig: P+= [srt(sp,x),srt(sp,y)]
    Ys=range(Yg*p,Yg*p+p); Xs=range(X*p,X*p+p)
    dY=span_yzw([(Pp,Ys),(P,Ys)]); dX=span_yzw([(Pp,Xs),(P,Xs)])
    r=rows_of(set(Pp),set(P)) if 'rows_of' in dir() else None
    H[(k,dY,dX)]+=1
print('p',p,'lambda',lam,'(|sigma|, dim Y-group yzw span, dim X-group yzw span) ->',dict(sorted(H.items())))
