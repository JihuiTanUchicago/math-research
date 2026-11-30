# r390.py (round 375): LB34 (owner's construct.py) for lambda = 2: keep its orbit products, recompute the corrections by
# rank factorization of the x-degree-2 residual (flattening Lambda^2 X x Lambda^2 W), and compare with LB34's count.
import sys
sys.path.insert(0,'/home/claude/math-research/experiments/exterior-lb/r034_generalization')
import construct as C
def bits(m): return [i for i in range(64*4) if m>>i&1]
def run(p,verify=True):
    F,n,k=C.construct(p)
    xdeg=lambda m: sum(1 for b in bits(m) if b<p)
    corr=[]; orb=[]
    for A,B in F:
        allA=[xdeg(m) for m in A]; allB=[xdeg(m) for m in B]
        if (set(allA)=={2} and set(allB)=={0}) or (set(allA)=={0} and set(allB)=={2}): corr.append((A,B))
        else: orb.append((A,B))
    tot={}
    for A,B in orb:
        for a in A:
            for b in B:
                if a&b: continue
                q=a|b; tot[q]=tot.get(q,0)^1
    Q=set()
    for a in range(p):
        for b in range(p):
            Q.add((1<<a)|(1<<(p+b))|(1<<(2*p+(a+b)%p))|(1<<(3*p+(a+2*b)%p)))
    R={q for q,v in tot.items() if v}^Q
    bad=[q for q in R if xdeg(q)!=2]
    # flattening: rows = x-pairs, columns = pure quadric monomials
    rows={}
    for q in R:
        xs=q&((1<<p)-1); pure=q>>p
        rows.setdefault(xs,set()).symmetric_difference_update({pure})
    pid={}
    for xs in rows:
        for c in rows[xs]: pid.setdefault(c,len(pid))
    basis=[]
    for xs in rows:
        v=sum(1<<pid[c] for c in rows[xs])
        for b in basis: v=min(v,v^b)
        if v: basis.append(v); basis.sort(reverse=True)
    r=len(basis)
    print('p',p,'LB34 total',len(F),'orbit-type products',len(orb),'LB34 corrections',len(corr),'| residual has non-x2 terms:',len(bad),'| rank of residual flattening',r,'| new total',len(orb)+r,flush=True)
for p in [int(a) for a in sys.argv[1:]]: run(p)
