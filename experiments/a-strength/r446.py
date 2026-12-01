# r446.py (round 444): check the hand-derived span of the (|sigma|,|L|)=(1,1) mixed case, eps=0, generic l:
# l in X:  span_yzw = <K0, W1, Z>,  W1=[sigma x y]+[s l y],  Z=[s x g^-d y]+[sigma x g^d y]+[s l g^d y]
# special l: add U=[s,l,g^d b] (l=g^d a), U=[s,l,g^-d b] (l=g^-2d a), V'=sum_{t~a,t!=a}[sigma t b]+[s l b] (l=g^-d a).
# l in Y:  symmetric (x<->y).  Generic = l not in {g^d x, g^-d x, g^-2d x} (resp. y).  Prints mismatches.
import sys
from itertools import permutations
PA=sys.argv[3:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]   # g shifts per group
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
def yzwspan(Plist):
    gens=[]
    for P in Plist:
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
    inv={i:c for c,i in pos.items()}
    return [frozenset(inv[i] for i in range(ny) if b>>i&1) for b in B if b.bit_length()<=ny]
def rk(vs):
    allc=sorted({c for v in vs for c in v}); pos={c:i for i,c in enumerate(allc)}; B=[]
    for v in vs:
        x=0
        for c in v: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    return len(B)
def C(*m): return canon(tuple(m))
ok=bad=skip=0; perms=list(permutations(range(3)))
for (S,X,Yg) in ([perms[int(PA[0])]] if PA else perms):
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d)
    for xi in range(p):
      for yi in range(p):
        x,y=X*p+xi,Yg*p+yi
        for l in [G*p+i for G in (X,Yg) for i in range(p) if G*p+i not in (x,y)]:
          a,b=(x,y) if l//p==X else (y,x)   # a: same group as l
          pred=[{C(s,x,y)},{C(sg,x,y)}^{C(s,l,b)},{C(s,a,gsh(b,-d))}^{C(sg,a,gsh(b,d))}^{C(s,l,gsh(b,d))}]
          if l==gsh(a,d): pred.append({C(s,l,gsh(b,d))}); skip+=1
          elif l==gsh(a,-2*d): pred.append({C(s,l,gsh(b,-d))}); skip+=1
          elif l==gsh(a,-d):
              V=set([C(s,l,b)])
              for t in range(a//p*p,a//p*p+p):
                  if t!=a: V^={C(sg,t,b)}
              pred.append(V); skip+=1
          sp=yzwspan([[srt(s,x),srt(s,y)],[srt(sg,x),srt(sg,y),srt(s,l)]])
          r1,r2,r3=rk(sp),rk(pred),rk(sp+pred)
          if r1==r2==r3==len(pred): ok+=1
          else:
            bad+=1
            if bad<=3: print('mismatch',(s,x,y,sg,l),r1,r2,r3)
print('p',p,'lam',lam,'eps=0: hand-derived span confirmed in',ok,'cases (of which special families',skip,'); mismatches',bad)
