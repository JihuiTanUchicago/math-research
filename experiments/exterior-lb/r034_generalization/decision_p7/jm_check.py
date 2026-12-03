"""Independent expansion of the two-row map and the orbit-fiber certificates."""
from itertools import combinations
from pathlib import Path
import ast
import json
from compare_check import pair_masks, target
from mixed_joint import solve, slots, edges


def rows(lam):
    return [{q^(1<<r) for q in target(lam) if q&(1<<r)} for r in (0,1)]


def mul(linear,form):
    out=set()
    for j in range(2,23):
        if linear>>j&1:
            for edge in form:
                if not edge>>j&1:
                    out.symmetric_difference_update({edge|(1<<j)})
    return out


def calibration():
    # L_0 = identity on Y; L_1 = multiplication by X modulo X^7+X+1.
    # Both X and X+1 are units as the polynomial has roots neither 0 nor 1.
    y=[1<<j for j in range(2,9)]
    shift=y[1:]+[y[0]^y[1]]
    ls=list(zip(y,shift))*2
    t=rows(3)
    for a,b in ((1,0),(0,1),(1,1)):
        l=[(a*u)^(b*v) for u,v in ls]
        goal=(t[0] if a else set())^(t[1] if b else set())
        cert,p,_=solve([(u,0) for u in l],[goal,set()])
        assert cert is None
        observed=set()
        for u,q in zip(l,p): observed ^= mul(u,q)
        assert observed==goal
    cert,p,_=solve(ls,t)
    assert p is None
    check_cert(ls,t,cert)
    print("three pencil targets pass with explicit preimages; joint target fails",
          "certificate",[(slots[k][0],slots[k][1]) for k in cert])


def check_cert(ls,t,cert):
    f=[set(),set()]
    for k in cert:
        r,q=slots[k]
        f[r].add(q)
    assert sum(len(v&w) for v,w in zip(f,t))%2
    for l in ls:
        for e in edges:
            assert sum(len(mul(u,[e])&v) for u,v in zip(l,f))%2==0


def fiber(lam,d):
    # Unknowns indexed by side and unordered pair at b=0. Build equations
    # by iterating output quartets and their six two-pair partitions.
    e=list(combinations(range(2,23),2))
    ix={p:i for i,p in enumerate(e)}
    def unshift(p,b):
        return tuple(sorted(2+7*((j-2)//7)+((j-2)%7-b*(lam if j>=16 else 1))%7 for j in p))
    def fixed(b,side):
        y=lambda j:2+j%7
        z=lambda j:9+j%7
        h=pow(lam,-1,7)
        a={(0,z(b+1-h)),(1,y(b-h))} if side==0 else {(0,z(b)),(1,y(b))}
        if d>>side&1: a.add((0,1))
        return a
    constants=[[fixed(b,s) for s in range(2)] for b in range(7)]
    bas={}
    desired=target(lam)
    for q in combinations(range(23),4):
        if q[0]>=2: break
        x=0
        y=int(sum(1<<j for j in q) in desired)
        for p in combinations(q,2):
            m=tuple(j for j in q if j not in p)
            for b,(left,right) in enumerate(constants):
                if p in left and m in right: y ^= 1
                if p[0]>=2:
                    j=ix[unshift(p,b)]
                    if m in right: x ^= 1<<j
                    if m in left: x ^= 1<<(210+j)
        while x:
            k=(x&-x).bit_length()-1
            if k not in bas:
                bas[k]=x,y
                break
            v,t=bas[k]
            x^=v
            y^=t
        if not x and y: return None
    free=0
    expr={}
    for k in reversed(range(420)):
        if k not in bas:
            free+=1
            expr[k]=1<<free
        else:
            x,y=bas[k]
            x ^= 1<<k
            while x:
                u=x&-x
                y^=expr[u.bit_length()-1]
                x^=u
            expr[k]=y
    if lam==3 and d in (1,2):
        line=Path(f"jm-residual3{d}.log").read_text().splitlines()[0]
        cert=ast.literal_eval(line.split("quartets ")[1])
        # Keep the ANF as its coefficient rows, including the constant
        # represented by index zero. Fold diagonal and transposed terms.
        poly=[0]*(free+1)
        for quartet in cert:
            q=[i for i in range(2,23) if quartet>>i&1]
            for pair in combinations(q,2):
                mate=tuple(j for j in q if j not in pair)
                for b in range(7):
                    a=expr[ix[unshift(pair,b)]]
                    c=expr[210+ix[unshift(mate,b)]]
                    while a:
                        u=a&-a
                        poly[u.bit_length()-1]^=c
                        a^=u
        assert poly[0]&1
        for i in range(1,free+1):
            assert ((poly[0]>>i)^poly[i]^(poly[i]>>i))&1==0
            for j in range(1,i):
                assert ((poly[i]>>j)^(poly[j]>>i))&1==0
        print("verified identically-one quartet parity",len(cert),"independent free variables",free)
    return free


if __name__=="__main__":
    calibration()
    for lam in (2,3):
        print("lambda",lam,"independent fiber nullities for d=0..3",[fiber(lam,d) for d in range(4)])
    for d in (1,2):
        factors=json.loads(Path(f"jm-unfold{d}.json").read_text())
        output=set()
        for a,b in factors:
            for left in a:
                for right in b:
                    if not left&right:
                        output.symmetric_difference_update({left|right})
        errors=output^target(3)
        cert=ast.literal_eval(Path(f"jm-residual3{d}.log").read_text().split("quartets ")[1])
        assert errors and all(m&3==0 for m in errors) and len(errors.intersection(cert))%2==0
        print("independent nonsymmetric expansion",d,"pure residuals",len(errors),"certificate parity zero")
    for name,rho in (("jm10",10),("leaf-14-33333333333333-135",14)):
        records=[json.loads(s.split(" ",1)[1]) for s in Path(name+".log").read_text().splitlines()
                 if s.startswith("mixed_joint_cut ")]
        models=[json.loads(s) for s in Path(name+".jsonl").read_text().splitlines()]
        assert len(models)==len(records)
        for model,cert in zip(models,records):
            ls=[]
            for i,pair in enumerate(model):
                for side in range(2):
                    if side==0 and i<14-rho: continue
                    masks=[m for j,m in enumerate(pair_masks) if int(pair[1-side],16)>>j&1]
                    ls.append(tuple(sum(m^(1<<r) for m in masks if m&3==1<<r) for r in (0,1)))
            check_cert(ls,rows(3),cert)
        print(name,"unrestricted joint-image separators independently verified",len(records))
