# r452.py (round 452): symbolic check, case (|L_X|,|L_Y|)=(1,1), eps=0, no chain (l != x-e, m != y-c).
# Points (u,v): u = ('x',k) meaning x+k e, or ('l',0) for a generic l; v likewise with y, c, m.
# Spans (hand-derived, R067 method with the extra (t,m) / (l,t) outputs):
#  K0=(x,y); W=(x-e,y-c)+(x,m)+(l,y);
#  X-type +e  (l=x+e):  V_X=(x,y-c)+(x+e,m)+(x-e,y);   X-type -2e (l=x-2e): U_X=(x-2e,y-c)+(x-e,m)
#  Y-type +c  (m=y+c):  V_Y=(x-e,y)+(l,y+c)+(x,y-c);   Y-type -2c (m=y-2c): U_Y=(x-e,y-2c)+(l,y-c)
# Claim: in all 9 type combinations the only unit vector of the span is K0.
from itertools import product
def X(k): return ('x',k)
def Y(k): return ('y',k)
res=[]
for tx,ty in product(['gen','+e','-2e'],['gen','+c','-2c']):
    l={'gen':('l',0),'+e':X(1),'-2e':X(-2)}[tx]; m={'gen':('m',0),'+c':Y(1),'-2c':Y(-2)}[ty]
    P=lambda u,v:(u,v)
    vecs=[{P(X(0),Y(0))},{P(X(-1),Y(-1)),P(X(0),m),P(l,Y(0))}]
    if tx=='+e': vecs.append({P(X(0),Y(-1)),P(X(1),m),P(X(-1),Y(0))})
    if tx=='-2e': vecs.append({P(X(-2),Y(-1)),P(X(-1),m)})
    if ty=='+c': vecs.append({P(X(-1),Y(0)),P(l,Y(1)),P(X(0),Y(-1))})
    if ty=='-2c': vecs.append({P(X(-1),Y(-2)),P(l,Y(-1))})
    units=set()
    for mask in range(1,1<<len(vecs)):
        s=set()
        for i,v in enumerate(vecs):
            if mask>>i&1: s^=v
        if len(s)==1: units|=s
    res.append((tx,ty,sorted(units)))
    print(tx,ty,'units:',sorted(units))
print('ALL ONLY K0' if all(u==[(('x',0),('y',0))] for *_,u in res) else 'OTHER UNITS FOUND')
