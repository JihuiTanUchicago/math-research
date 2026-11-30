# calibration of r405's graph criterion against linear algebra on random valid configurations
import sys,random
sys.argv=['x',sys.argv[1],sys.argv[2]]
src=open('r405.py').read().split("hist={}; best=(0,None)")[0]
exec(src)
def la(P,Pp):
    gs=[]
    for Q in (P,Pp):
        for t in range(n):
            v=0
            for m in Q:
                if t not in m: v^=1<<oid((t,)+m)
            if v: gs.append(v)
    B=basis_of(gs); return [a for a in range(p) if red(B,Trow[a])==0]
random.seed(1); bad=0; tested=0; multi=0
while tested<3000:
    m0,m0b,m1,m2=random.sample(cross,4)
    if random.random()<0.5: m1=(m0[0],random.choice([v for v in range(n) if v//p!=m0[0]//p])); m1=tuple(sorted(m1))
    s=set()
    for m in (m1,m2):
        for mm in (m0,m0b):
            k=q(m,mm)
            if k is not None: s^={k}
    if s or m1==m2 or m1 in (m0,m0b) and False: continue
    g=rows(((m0,m0b),(m1,m2))); l=la((m1,m2),(m0,m0b)); tested+=1; bad+=(g!=l); multi+=len(g)>=1
print('p',p,'lambda',lam,'tested',tested,'disagreements',bad,'with >=1 row',multi)
