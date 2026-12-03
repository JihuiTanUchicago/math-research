"""Independent affine restriction and coefficient check of a pure quartet parity."""
from itertools import combinations
from pathlib import Path
import json

pairs=list(combinations(range(2,23),2))
index={e:j for j,e in enumerate(pairs)}


def system(mask,lam,individual=False):
    inv=pow(lam,-1,7)
    fixed=[]
    for b in range(7):
        fixed.extend([ {(0,9+(b+1-inv)%7),(1,2+(b-inv)%7)},
                       {(0,9+b),(1,2+b)} ])
    if mask is not None:
        for j,f in enumerate(fixed):
            if mask>>(j if individual else j%2)&1: f.add((0,1))
    target={(r,2+b,9+(r+b)%7,16+(r+lam*b)%7) for r in (0,1) for b in range(7)}
    basis={}
    for q in combinations(range(23),4):
        if q[0]>=2: break
        if mask is None and q[1]==1: continue
        x=0
        rhs=int(q in target)
        for e in combinations(q,2):
            g=tuple(v for v in q if v not in e)
            for j,partner in enumerate(fixed):
                if g in partner and e[0]>=2:
                    x^=1<<((j^1)*210+index[e])
                if j%2==0 and e in partner and g in fixed[j^1]: rhs^=1
        while x:
            k=(x&-x).bit_length()-1
            if k not in basis:
                basis[k]=(x,rhs)
                break
            w,c=basis[k]
            x^=w
            rhs^=c
        if not x and rhs: return None
    expr=[0]*2940
    free=0
    for k in reversed(range(2940)):
        if k not in basis:
            free+=1
            expr[k]=1<<free
        else:
            x,rhs=basis[k]
            x^=1<<k
            while x:
                b=x&-x
                rhs^=expr[b.bit_length()-1]
                x^=b
            expr[k]=rhs
    return expr,free


def parity(cert,expr,n):
    mat=[0]*(n+1)
    for mask in cert:
        q=tuple(v for v in range(2,23) if mask>>v&1)
        assert len(q)==4
        for e in combinations(q,2):
            g=tuple(v for v in q if v not in e)
            for b in range(7):
                x=expr[420*b+index[e]]
                y=expr[420*b+210+index[g]]
                while x:
                    u=x&-x
                    mat[u.bit_length()-1]^=y
                    x^=u
    count=0
    for i in range(1,n+1):
        count+=((mat[i]>>i)^mat[i]^(mat[0]>>i))&1
        for j in range(1,i):
            count+=((mat[i]>>j)^(mat[j]>>i))&1
    return mat[0]&1,count


if __name__=="__main__":
    cert=json.loads(Path("uf-cert1.json").read_text())
    assert cert==json.loads(Path("uf-cert2.json").read_text())
    for mask in (0,1,2,3,None):
        res=system(mask,3)
        if res is None:
            print("mask",mask,"row equations inconsistent")
        else:
            expr,n=res
            ct,nonconstant=parity(cert,expr,n)
            print("mask",mask,"free",n,"constant",ct,"nonconstant coefficients",nonconstant)
            if mask in (1,2): assert (ct,nonconstant)==(1,0)
    for pattern in (1,2):
        expr,n=system(pattern,3,True)
        old=parity(cert,expr,n)
        revised=json.loads(Path(f"uf-certsingle{pattern}.json").read_text())
        new=parity(revised,expr,n)
        assert old[1]>0 and new==(1,0)
        print("single scalar bit mask",pattern,"free",n,"old parity (constant, nonconstant terms)",old,
              "new support",len(revised),"new parity",new)
