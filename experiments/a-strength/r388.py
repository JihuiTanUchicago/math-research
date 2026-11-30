# r388.py (round 374): check of the star table (section 27): the non-yzw parts of Tr(l P) as XORs of stars in F_p.
import random
p,lam=11,3; rnd=random.Random(7); bad=0
def inv(cub):           # invariant of a cubic orbit class: type + invariant data
    G=''.join(sorted(g for g,_ in cub)); d={}
    ys=sorted(i for g,i in cub if g=='y'); zs=sorted(j for g,j in cub if g=='z'); ws=sorted(k for g,k in cub if g=='w')
    if G=='yyz': return ('yyz',frozenset({(zs[0]-ys[0])%p,(zs[0]-ys[1])%p}))
    if G=='yzz': return ('yzz',frozenset({(zs[0]-ys[0])%p,(zs[1]-ys[0])%p}))
    if G=='wyy': return ('yyw',frozenset({(ws[0]-lam*ys[0])%p,(ws[0]-lam*ys[1])%p}))
    if G=='wwy': return ('yww',frozenset({(ws[0]-lam*ys[0])%p,(ws[1]-lam*ys[0])%p}))
    if G=='wzz': return ('zzw',frozenset({(ws[0]-lam*zs[0])%p,(ws[0]-lam*zs[1])%p}))
    if G=='wwz': return ('zww',frozenset({(ws[0]-lam*zs[0])%p,(ws[1]-lam*zs[0])%p}))
    return ('yzw',((zs[0]-ys[0])%p,(ws[0]-lam*ys[0])%p))
for trial in range(2000):
    P=set()
    for _ in range(rnd.randint(1,6)):
        G=rnd.choice(['yz','yw','zw']); P^={(G,rnd.randrange(p),rnd.randrange(p))}
    al={g:{i for i in range(p) if rnd.random()<0.3} for g in 'yzw'}
    direct={}
    for G,u,v in P:
        m={(G[0],u),(G[1],v)}
        for g in 'yzw':
            for t in al[g]:
                if (g,t) in m: continue
                key=inv(list(m)+[(g,t)])
                if key[0]=='yzw': continue
                direct[key]=direct.get(key,0)^1
    D={k for k,v in direct.items() if v}
    star={}
    def add(typ,c,leaves):
        for x in leaves:
            if x%p!=c%p: k=(typ,frozenset({c%p,x%p})); star[k]=star.get(k,0)^1
    for G,u,v in P:
        if G=='yz':
            i,j=u,v; add('yyz',j-i,[j-t for t in al['y']]); add('yzz',j-i,[t-i for t in al['z']])
        if G=='yw':
            i,k=u,v; add('yyw',k-lam*i,[k-lam*t for t in al['y']]); add('yww',k-lam*i,[t-lam*i for t in al['w']])
        if G=='zw':
            j,k=u,v; add('zzw',k-lam*j,[k-lam*t for t in al['z']]); add('zww',k-lam*j,[t-lam*j for t in al['w']])
    S={k for k,v in star.items() if v}
    if D!=S: bad+=1
print('random checks 2000, mismatches',bad)
