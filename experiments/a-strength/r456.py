# r456.py (round 456): singleton X-group solutions (eps=0): gamma = delta_t (t != x, gamma_x = 0) plus some alpha with
# vanishing X^2S part exists iff (t = x-e and L_X in {{x-2e},{x-e,x-2e}}) or (t = x+e and L_X in {{}, {x+e}}).
# Exhaustive over L_X subsets of size <= 3 (all), random L_Y, all perms and d, p given.
import sys,random
from itertools import permutations,combinations
sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]; random.seed(3)
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
def rowvec(g,pos):
    v=0
    for c in g:
        if not isyzw(c): v|=1<<pos[c]
    return v
tot=bad=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d); x=X*p+random.randrange(p); y=Yg*p+random.randrange(p)
    others=[X*p+i for i in range(p) if X*p+i!=x]
    for r in range(0,4):
      for LX in combinations(others,r):
        LY=random.sample([Yg*p+i for i in range(p) if Yg*p+i!=y],random.randint(0,2))
        P={srt(sg,x),srt(sg,y)}
        for l in list(LX)+LY: P^={srt(s,l)}
        Pp=[srt(s,x),srt(s,y)]
        A={};G={}
        for t in range(X*p,X*p+p):
            ga=set(); gb=set()
            for m in Pp:
                if t not in m: ga^={canon((t,)+m)}
            for m in P:
                if t not in m: gb^={canon((t,)+m)}
            if t!=x: A[t]=ga
            G[t]=gb
        cls=sorted({c for g in list(A.values())+list(G.values()) for c in g if not isyzw(c)}); pos={c:i for i,c in enumerate(cls)}
        # alpha span (reduced basis)
        B=[]
        for t,g in A.items():
            v=rowvec(g,pos)
            for b in B: v=min(v,v^b)
            if v: B.append(v); B.sort(reverse=True)
        found=set()
        for t in G:
            if t==x: continue
            v=rowvec(G[t],pos)
            for b in B: v=min(v,v^b)
            if v==0: found.add(t)
        exp=set(); LXs=set(LX)
        if LXs in ({gsh(x,-2*d)},{gsh(x,-d),gsh(x,-2*d)}): exp.add(gsh(x,-d))
        if LXs in (set(),{gsh(x,d)}): exp.add(gsh(x,d))
        tot+=1
        if found!=exp:
            bad+=1
            if bad<=3: print('mismatch',(S,X,Yg,d,x,LX,LY),found,exp)
print('p',p,'lam',lam,'singleton X-solutions as predicted in',tot-bad,'of',tot)
