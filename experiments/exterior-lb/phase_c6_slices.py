from pilot import *
from itertools import product,combinations
from collections import Counter
E=Exterior(12)
ff=[13918220,818701580,35184506306580,9077567999967512,2199291691032,2305843558969770508,9126805516,576460769483818004]
U=[0]*256
for i in range(1,256):
    b=i&-i;U[i]=U[i^b]^ff[b.bit_length()-1]
Q={sum(1<<(3*i+v) for i,v in enumerate((a,b,(a+b)%3,(a+2*b)%3))) for a,b in product(range(3),repeat=2)}
hist=Counter();killed=set();good=[]
for g in range(4):
    for c in range(1,8):
        z=1<<(3*g);gm=7<<(3*g)
        def proj(S):
            out=set()
            for q in S:
                v=(q&gm)>>(3*g)
                if v.bit_count()>1:continue
                if v and not v&c:continue
                u=(q&~gm)|(z if v else 0)
                out^={u}
            return out
        T={q^z for q in proj(Q)}
        parity=0
        for a,b,d in combinations(T,3):
            if not (a&b or a&d or b&d):parity^=1
        hist[c.bit_count(),parity]+=1
        if parity:
            good.append((g,c));killed|={u for u in range(1,256) if not proj(E.decode2(U[u]))}
print('slice gamma3 histogram',sorted(hist.items()),'full height slices',len(good),'lines killed',len(killed),sorted(killed))
assert len(good)==16 and killed=={3}
