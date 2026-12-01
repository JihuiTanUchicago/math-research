# r444.py (round 442): mixed normal form: identify the yzw unit vectors of the full span.
# K0 = canon(s,x,y) is always a unit (x*P' = xsy). Classify any second unit by matching it to triples built from s,x,y,sigma,L.
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
src=open('r423.py').read().split("random.seed(1)")[0]
exec(src)
from collections import Counter
srt=lambda u,v: tuple(sorted((u,v)))
def units(P_list):
    gens=[]
    for P in P_list:
        for t in range(n):
            v=set()
            for m in P:
                if t not in m: v^={canon((t,)+m)}
            if v: gens.append(v)
    allc=sorted({c for g in gens for c in g},key=lambda c:(isyzw(c),c))
    pos={c:i for i,c in enumerate(reversed(allc))}; ny=sum(1 for c in allc if isyzw(c))
    inv={i:c for c,i in pos.items()}
    B=[]
    for g in gens:
        x=0
        for c in g: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    Y=[b for b in B if b.bit_length()<=ny]
    def red2(v):
        for b in Y: v=min(v,v^b)
        return v
    return [inv[i] for i in range(ny) if red2(1<<i)==0], len(Y)
H=Counter(); EX=[]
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
    U,d=units([Pp,list(P)])
    K0=canon((s,x,y))
    names={K0:'K0'}
    for sp in sig: names.setdefault(canon((sp,x,y)),'sig.x.y')
    for l in L:
        for o in (x,y):
            if l//p!=o//p: names.setdefault(canon((s,l,o)),'s.L.'+('x' if o==x else 'y'))
        for sp in sig: names.setdefault(canon((sp,l,x if l//p!=x//p else y)),'sig.L.other')
    for a in L:
        for b in L:
            if a//p!=b//p: names.setdefault(canon((s,a,b)),'s.L.L')
    lab=tuple(sorted(names.get(c,'other') for c in U))
    H[(eps,lab)]+=1
    if 'other' in lab and len(EX)<3: EX.append((s,x,y,sig,L,eps,U))
print('p',p,'lambda',lam,'(eps, unit labels) ->',dict(sorted(H.items())))
for e in EX: print('example other:',e)
