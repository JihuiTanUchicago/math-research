# r449.py (round 447): support lemma for the A-group (A = group of x) in the mixed form |sigma|=1, |L_A|<=2, eps=0:
# in every combination of generators t*P' (alpha_t), t*P (gamma_t), t in A, whose non-yzw part vanishes,
# gamma_t != 0 (t != x) only for t in T* = {x-e, l1, l2} & {x+e, l1+e, l2+e}.  Exhaustive over l1,l2 (L_A), x, d, one
# random L_B, all six group permutations.
import sys,random
from itertools import permutations,combinations
PA=sys.argv[3:]; sys.argv=sys.argv[:3]+['1','0']
exec(open('r444.py').read().split("H=Counter(); EX=[]")[0])
SH=[1,1,lam]; random.seed(5)
def gsh(v,c): G=v//p; return G*p+(v%p+SH[G]*c)%p
def nullspace_support(gens,isbad):
    # gens: list of (label, set of classes); find all labels appearing with nonzero coeff in some combination with no bad class
    cls=sorted({c for _,g in gens for c in g if isbad(c)}); pos={c:i for i,c in enumerate(cls)}
    m=len(gens); rows=[]
    for j,(lab,g) in enumerate(gens):
        v=0
        for c in g:
            if isbad(c): v^=1<<pos[c]
        rows.append((v,1<<j))
    # gaussian elimination on v, track combos
    basis=[]  # (v,combo) with distinct leading bits
    kern=[]
    for v,cmb in rows:
        for bv,bc in basis:
            if v^bv<v: v^=bv; cmb^=bc
        if v: basis.append((v,cmb)); basis.sort(key=lambda z:-z[0])
        else: kern.append(cmb)
    sup=0
    for k in kern: sup|=k
    return {gens[j][0] for j in range(m) if sup>>j&1}
bad=0; tot=0
for (S,X,Yg) in permutations(range(3)):
  s=S*p
  for d in range(1,p):
    sg=gsh(s,d)
    for xi in range(p):
      x=X*p+xi; y=Yg*p+random.randrange(p); e_x=lambda k: gsh(x,k*d)
      for LA in combinations([X*p+i for i in range(p) if X*p+i!=x],2):
        LB=random.sample([Yg*p+i for i in range(p) if Yg*p+i!=y],random.randint(0,2))
        P={srt(sg,x),srt(sg,y)}
        for l in list(LA)+LB: P^={srt(s,l)}
        Pp=[srt(s,x),srt(s,y)]
        gens=[]
        for t in range(X*p,X*p+p):
            ga=set(); gb=set()
            for m in Pp:
                if t not in m: ga^={canon((t,)+m)}
            for m in P:
                if t not in m: gb^={canon((t,)+m)}
            if ga: gens.append((('a',t),ga))
            if gb: gens.append((('g',t),gb))
        sup=nullspace_support(gens,lambda c: not isyzw(c))
        l1,l2=LA
        Tst={gsh(x,-d),l1,l2}&{gsh(x,d),gsh(l1,d),gsh(l2,d)}
        G={t for (k,t) in sup if k=='g' and t!=x}
        tot+=1
        if not G<=Tst:
            bad+=1
            if bad<=3: print('violation',(s,x,y,sg,LA,LB),sorted(G),sorted(Tst))
print('p',p,'lam',lam,'support lemma checked',tot,'violations',bad)
