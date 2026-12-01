# r459.py (round 459): |sigma|=2 (sigma_i = g^{d_i} s), L={l}, l in X, eps=0.
# (a) Y-group yzw span = <K0, B>, B = sum_i [sigma_i x y] + [s l y].
# (b) if l not in {x-e1, x-e2}: X-group gamma support subset V & (V+e1) & (V+e2), V={x, x-e1, x-e2, l}.
import sys
from itertools import permutations,combinations
sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
src=open('r449.py').read(); exec(src[src.index("def nullspace_support"):src.index("bad=0; tot=0")])
def rk(vs):
    allc=sorted({c for v in vs for c in v}); pos={c:i for i,c in enumerate(allc)}; B=[]
    for v in vs:
        x=0
        for c in v: x|=1<<pos[c]
        for b in B: x=min(x,x^b)
        if x: B.append(x); B.sort(reverse=True)
    return len(B)
def group_gens(G0,Pp,P):
    gens=[]
    for t in range(G0*p,G0*p+p):
        ga=set(); gb=set()
        for m in Pp:
            if t not in m: ga^={canon((t,)+m)}
        for m in P:
            if t not in m: gb^={canon((t,)+m)}
        if ga: gens.append((('a',t),ga))
        if gb: gens.append((('g',t),gb))
    return gens
def yzw_of_kernel(gens):
    cls=sorted({c for _,g in gens for c in g if not isyzw(c)}); pos={c:i for i,c in enumerate(cls)}
    basis=[]; out=[]
    for lab,g in gens:
        v=0
        for c in g:
            if not isyzw(c): v^=1<<pos[c]
        y={c for c in g if isyzw(c)}
        for bv,by in basis:
            if v^bv<v: v^=bv; y=y^by
        if v: basis.append((v,y)); basis.sort(key=lambda z:-z[0])
        else: out.append(y)
    return out
oka=bada=okb=badb=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d1,d2 in combinations(range(1,p),2):
    s1,s2=gsh(s,d1),gsh(s,d2)
    for xi in range(p):
      x=X*p+xi; y=Yg*p+(xi*3+1)%p
      for l in [X*p+i for i in range(p) if X*p+i!=x]:
        P={srt(s1,x),srt(s1,y),srt(s2,x),srt(s2,y),srt(s,l)}; Pp=[srt(s,x),srt(s,y)]
        Yout=yzw_of_kernel(group_gens(Yg,Pp,P))
        pred=[{canon((s,x,y))},{canon((s1,x,y))}^{canon((s2,x,y))}^{canon((s,l,y))}]
        if rk(Yout)==rk(pred)==rk(Yout+pred): oka+=1
        else: bada+=1
        e1,e2=d1,d2
        if l not in (gsh(x,-e1),gsh(x,-e2)):
            V={x,gsh(x,-e1),gsh(x,-e2),l}
            allowed=V&{gsh(v,e1) for v in V}&{gsh(v,e2) for v in V}
            sup={t for (k,t) in nullspace_support(group_gens(X,Pp,P),lambda c: not isyzw(c)) if k=='g'}
            if sup<=allowed|{x}: okb+=1
            else:
                badb+=1
                if badb<=3: print('b-violation',(S,X,Yg,d1,d2,x,l),sup,allowed)
print('p',p,'lam',lam,'(a) Y-span=<K0,B>:',oka,'ok',bada,'bad; (b) X-support:',okb,'ok',badb,'bad')
