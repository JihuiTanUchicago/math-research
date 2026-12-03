"""Linear completion of a calibrated translation orbit with free pure seed forms."""
from itertools import product
from mixed_joint import edges, triples
from decide import code_target, wedge


def vertex(group,i):
    return 1<<(2+7*group+i%7)


def mixed(lam,b):
    h=pow(lam,-1,7)
    y=lambda i:vertex(0,i)
    z=lambda i:vertex(1,i)
    return [{1|z(b+1-h),2|y(b-h)}, {1|z(b),2|y(b)}]


def shift(edge,b,lam):
    return sum(vertex(g,j+b*(lam if g==2 else 1)) for g in range(3)
               for j in range(7) if edge&vertex(g,j))


def literal(lam):
    h=pow(lam,-1,7)
    out=[]
    for b in range(7):
        a,c=mixed(lam,b)
        w=vertex(2,lam*b)
        out.append((a|{vertex(0,b)|w},c|{vertex(1,b+1-h)|w}))
    return out


def expand(factors):
    output=set()
    for a,b in factors:
        output ^= wedge(a,b)
    return output


def linear(lam,d):
    target={sum(1<<i for i in q) for q in code_target(7,lam)}
    constant=[]
    for b in range(7):
        pair=mixed(lam,b)
        for i in range(2):
            if d>>i&1:
                pair[i].add(3)
        constant.append(pair)
    rhs=target^expand(constant)
    rows={q:0 for q in rhs}
    for side,e in product(range(2),range(len(edges))):
        col=set()
        for b in range(7):
            col ^= wedge({shift(edges[e],b,lam)},constant[b][1-side])
        for q in col:
            rows[q]=rows.get(q,0)|(1<<(side*len(edges)+e))
    basis={}
    for q,x in sorted(rows.items(),key=lambda item:item[1].bit_count()):
        y=int(q in rhs)
        while x:
            j=x.bit_length()-1
            if j not in basis:
                basis[j]=x,y
                break
            w,t=basis[j]
            x^=w
            y^=t
        if not x and y:
            return None
    # Affine parametrization: bit zero is the constant, other bits are free parameters.
    expressions=[]
    free=0
    for j in range(2*len(edges)):
        if j not in basis:
            free+=1
            expressions.append(1<<free)
        else:
            x,y=basis[j]
            x^=1<<j
            while x:
                bit=x&-x
                y^=expressions[bit.bit_length()-1]
                x^=bit
            expressions.append(y)
    return constant,expressions,free


def instantiate(lam,constant,expressions,params):
    out=[]
    for b in range(7):
        out.append([constant[b][side]|{shift(e,b,lam) for j,e in enumerate(edges)
                    if (expressions[side*210+j]&params).bit_count()%2} for side in (0,1)])
    return out


if __name__=="__main__":
    for lam,d in product((2,3),range(4)):
        result=linear(lam,d)
        if result is None:
            print(lam,d,"linear system inconsistent")
            continue
        c,expr,free=result
        target={sum(1<<i for i in q) for q in code_target(7,lam)}
        q=expand(instantiate(lam,c,expr,1))
        assert not any(m&3 for m in q^target)
        print(lam,d,"free",free,"pure quartic errors at zero parameters",len(q^target))
        if lam==2 and d==0:
            witness=literal(2)
            # Recover free coordinates by independently solving the affine
            # equations for the known seed, including all pivot coordinates.
            eq={}
            for j,f in enumerate(expr):
                a=f>>1
                b=(f&1)^int(edges[j%210] in witness[0][j//210])
                while a:
                    k=a.bit_length()-1
                    if k not in eq:
                        eq[k]=a,b
                        break
                    v,t=eq[k]
                    a^=v
                    b^=t
                assert a or not b
            params=0
            for k,(a,b) in sorted(eq.items()):
                if (a&params).bit_count()%2^b: params|=1<<k
            restored=instantiate(lam,c,expr,1|(params<<1))
            assert all(list(w)==p for w,p in zip(witness,restored)) and expand(restored)==target
            print("harmonic affine coordinates recover literal LB39; 14 terms")
