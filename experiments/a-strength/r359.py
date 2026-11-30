# r359.py (round 349): cost in problem (star) induced by explicit H-invariant decompositions of Q_p (lambda = 2):
# sum of the F_2 flattening ranks of the three cross-pair blocks T_12, T_13, T_14 of the (1,1,1,1) part of the lift
# (= sum of the dimensions of the subspaces on the lines of the three classes; <= 6 * number of products).
import sys
sys.path.insert(0,'/home/claude/math-research/experiments/exterior-lb/r034_generalization')
import construct as C
def f2rank(rows):
    b=[]
    for v in rows:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
def blocks(p,F):
    T={1:{},2:{},3:{}}
    def gi(m):
        bits=[i for i in range(4*p) if m>>i&1]; return [(b//p,b%p) for b in bits]
    for A,B in F:
        for X,Y in ((A,B),(B,A)):
            for m1 in X:
                g1=gi(m1)
                if g1[0][0]!=0 or g1[1][0]==0: continue
                for m2 in Y:
                    g2=gi(m2)
                    if sorted([g1[0][0],g1[1][0],g2[0][0],g2[1][0]])!=[0,1,2,3]: continue
                    idx=[None]*4
                    for g,i in g1+g2: idx[g]=i
                    k=tuple(idx); d=T[g1[1][0]]; d[k]=d.get(k,0)^1
    return T
def cost(p,F):
    T=blocks(p,F); tot={}; rk=[]
    for partner in (1,2,3):
        oth=[g for g in (1,2,3) if g!=partner]; rows={}
        for idx,v in T[partner].items():
            if not v: continue
            tot[idx]=tot.get(idx,0)^1
            rk_=(idx[0],idx[partner]); rows[rk_]=rows.get(rk_,0)^(1<<(idx[oth[0]]*p+idx[oth[1]]))
        rk.append(f2rank(list(rows.values())))
    ok={k for k,v in tot.items() if v}=={(a,b,(a+b)%p,(a+2*b)%p) for a in range(p) for b in range(p)}
    return rk,ok
for p in (5,7,11,13,17,19,23):
    F,n,k=C.construct(p); rk,ok=cost(p,F)
    print('p',p,'LB34 products',len(F),'block ranks (xy|zw, xz|yw, xw|yz)',rk,'star cost',sum(rk),'ratio cost/p^2 %.3f'%(sum(rk)/p/p),'sum is Q_p:',ok,'| monomial decomposition: cost',p*p,flush=True)
