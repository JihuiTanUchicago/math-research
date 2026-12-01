# r427.py (round 414): targeted audit of R063: P' = m0=(u0,v0); P = Gamma (1 or 2 monomials (u0,w)) + random alpha=(u0,v),
# beta=(u,v0) sets (0..4 each), Delta empty. Report max rows; for 3-row cases record |Gamma|, |B|.
import sys,random
TR=int(sys.argv[3]); random.seed(int(sys.argv[4])); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
from collections import Counter
H=Counter(); three=Counter()
for it in range(TR):
    m0=random.choice(reps); u0,v0=m0; U,V=u0//p,v0//p; Wg=3-U-V
    srt=lambda a,b: tuple(sorted((a,b)))
    g=random.choice([1,2])
    Gm=[srt(u0,Wg*p+w) for w in random.sample(range(p),g)]
    Am=[srt(u0,V*p+v) for v in random.sample([x for x in range(p) if V*p+x!=v0],random.randint(0,4))]
    Bm=[srt(U*p+u,v0) for u in random.sample([x for x in range(p) if U*p+x!=u0],random.randint(0,4))]
    P=tuple(Gm+Am+Bm)
    B=basis_of(basis_of(G1[m0])+gens_P(P)); r=sum(1 for a in range(p) if red(B,Trow[a])==0)
    H[(g,r)]+=1
    if r==3: three[(g,len(Bm))]+=1
print('p',p,'lambda',lam,TR,'trials: (|Gamma|, rows) ->',dict(sorted(H.items())),'| 3-row cases by (|Gamma|,|B|):',dict(three))
