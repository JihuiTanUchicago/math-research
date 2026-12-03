"""An assignment-dependent quotient projection for the first row."""
from itertools import combinations
from mixed_joint import partners

def images(forms):
    cols=[1<<i for i in range(21)]
    remaining=list(forms)
    for j,x in enumerate(remaining):
        pivot=x&-x
        if not pivot: continue
        for k in range(j+1,len(remaining)):
            if remaining[k]&pivot: remaining[k]^=x
        cols=[v^x if v&pivot else v for v in cols]
    return cols

def terms(cols,lam):
    out=set()
    for b in range(7):
        a,z,w=(cols[b],cols[7+b],cols[14+(lam*b)%7])
        while a:
            i=a&-a; a^=i
            y=z&~i
            while y:
                j=y&-y; y^=j
                h=w&~(i|j)
                while h:
                    k=h&-h; h^=k
                    out.symmetric_difference_update((i|j|k,))
    return out

def emit(probes,lam,rho,names,index):
    if not probes or len(set(probes))!=len(probes) or any(m<=0 or m>=1<<21 or m.bit_count()!=3 for m in probes):
        raise ValueError("expected distinct quotient triples")
    script=[]
    def vec(name,expr):
        script.append(f"(define-fun {name} () (_ BitVec 21) {expr})")
        return name
    def bit(x,k): return f"(= ((_ extract {k} {k}) {x}) #b1)"
    def parity(x):
        return "(xor "+" ".join(bit(x,i) for i in range(21))+")"
    live=[]
    for j,(i,mate) in enumerate(partners(rho)):
        bits=[names["ab"[mate]][i][index[0,2+k]] for k in reversed(range(21))]
        live.append(vec(f"qr0_{j}","(concat "+" ".join(f"(ite {v} #b1 #b0)" for v in bits)+")"))
    steps=[]
    for j in range(rho):
        x=live[j]
        p=vec(f"qp{j}",f"(bvand {x} (bvneg {x}))")
        steps.append((x,p))
        for k in range(j+1,rho):
            y=live[k]
            live[k]=vec(f"qr{j+1}_{k}",f"(ite (= (bvand {y} {p}) (_ bv0 21)) {y} (bvxor {y} {x}))")
    dual={}
    for k in range(21):
        if not any(m>>k&1 for m in probes): continue
        v=f"(_ bv{1<<k} 21)"
        for j in reversed(range(rho)):
            x,p=steps[j]
            v=vec(f"qd{k}_{j}",f"(ite {parity(f'(bvand {v} {x})')} (bvxor {v} {p}) {v})")
        dual[k]=v
    from itertools import permutations
    for mask in probes:
        a,b,c=[dual[k] for k in range(21) if mask>>k&1]
        monomials=[f"(and {bit(a,i)} {bit(b,j)} {bit(c,k)})"
                   for n in range(7) for i,j,k in permutations((n,7+n,14+(lam*n)%7))]
        script.append("(assert (not (xor "+" ".join(monomials)+")))")
    return script
