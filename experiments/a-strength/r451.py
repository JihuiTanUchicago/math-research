# r451.py (round 451): S-group support lemma, eps=1, |sigma|=1, general L.  Index S by j (g^j s); K_X={k: g^k x in L},
# K_Y likewise.  Claims: (a) always gamma_k=0 for k in K_X ^ K_Y (k != 0, d);  (b) if -d not in K_X u K_Y then
# supp gamma subset {0,d} u -(K_X & K_Y).  Kernel support computed exactly from S-group generators.
import sys,random
from itertools import permutations
sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
exec(open('r449.py').read().split("def nullspace_support")[1].split("bad=0; tot=0")[0].join(["def nullspace_support",""]) if False else "")
SH=[1,1,lam]; random.seed(7)
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
def kidx(v,a): return ((v-a)*pow(SH[v//p],-1,p))%p
src=open('r449.py').read(); i=src.index("def nullspace_support"); j=src.index("bad=0; tot=0")
exec(src[i:j])
ta=tb=0; ba=bb=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d)
    for rep in range(40):
      x,y=X*p+random.randrange(p),Yg*p+random.randrange(p)
      LX=random.sample([X*p+i for i in range(p) if X*p+i!=x],random.randint(0,3))
      LY=random.sample([Yg*p+i for i in range(p) if Yg*p+i!=y],random.randint(0,3))
      if not LX and not LY: continue
      P={srt(sg,x),srt(sg,y),srt(x,y)}
      for l in LX+LY: P^={srt(s,l)}
      Pp=[srt(s,x),srt(s,y)]
      gens=[]
      for t in range(S*p,S*p+p):
        ga=set(); gb=set()
        for m in Pp:
          if t not in m: ga^={canon((t,)+m)}
        for m in P:
          if t not in m: gb^={canon((t,)+m)}
        if ga: gens.append((('a',t),ga))
        if gb: gens.append((('g',t),gb))
      sup=nullspace_support(gens,lambda c: not isyzw(c))
      J={kidx(t,s) for (kk,t) in sup if kk=='g'}
      KX={kidx(l,x) for l in LX}; KY={kidx(l,y) for l in LY}
      ta+=1
      if J & ((KX^KY)-{0,d}): ba+=1; print('a-violation',S,X,Yg,d,KX,KY,J) if ba<=3 else None
      if (-d)%p not in KX|KY:
        tb+=1
        if not J <= ({0,d}|{(-k)%p for k in KX&KY}):
          bb+=1; print('b-violation',S,X,Yg,d,KX,KY,J) if bb<=3 else None
print('p',p,'lam',lam,'(a) checked',ta,'violations',ba,'; (b) checked',tb,'violations',bb)
