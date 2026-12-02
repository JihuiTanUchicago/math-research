"""Certify rank at least two modulo a sampled restricted quadratic span."""
from itertools import combinations
from functools import lru_cache


def insert(basis,x):
    while x:
        j=x.bit_length()-1
        if j not in basis:
            basis[j]=x
            return True
        x^=basis[j]
    return False


@lru_cache(maxsize=16)
def coordinates(indices):
    units=[1<<i for i in indices]
    pairs=[a|b for a,b in combinations(units,2)]
    quartets={sum(q):1<<j for j,q in enumerate(combinations(units,4))}
    # Source bit j in a form at pairs[j] contributes to this output.
    wedges=[[(1<<j,quartets[p|q]) for j,p in enumerate(pairs) if not p&q]
            for q in pairs]
    return units,pairs,quartets,wedges


def certificate(indices,forms,row):
    units,pairs,quartets,wedges=coordinates(tuple(indices))
    allowed=sum(units)
    h={}
    for form in forms:
        insert(h,sum(1<<i for i,p in enumerate(pairs) if p in form))
    ideal={}
    for form in h.values():
        for mapping in wedges:
            insert(ideal,sum(out for bit,out in mapping if form&bit))
    rank=len(ideal)
    row=[t for t in row if t&allowed==t]
    for v in units:
        col=sum(quartets[t|v] for t in row if not t&v)
        if not insert(ideal,col):
            return None
    return h,rank


def choose(forms,rows):
    # Each subset contains complete first-row blocks. A failed search yields no cut.
    for dimension in (13,14,15,16,17,21):
        order=[2+i+7*k for i in range(7) for k in range(3)]
        indices=sorted(order[:dimension])
        for r,row in enumerate(rows):
            result=certificate(indices,forms,row)
            if result:
                h,rank=result
                return indices,r,h,rank
    return None


def emit(indices,h,active,pair_index,zeros,threshold=2):
    """Rank >=2 after quotient by H. Use systematic quotient coordinates."""
    pairs=list(combinations(indices,2))
    basis=h.copy()
    for j in sorted(h):
        for k in h:
            if k>j and basis[k]>>j&1:
                basis[k]^=basis[j]
    free=[i for i in range(len(pairs)) if i not in h]
    if threshold not in (2,3) or len(free)<threshold:
        raise ValueError("invalid rank-cut certificate")
    width=len(free)
    zero=f"(_ bv0 {width})"
    residuals=[]
    for factor in active:
        bits=[]
        for i in reversed(free):
            terms=[factor[pair_index[pairs[k]]] for k in [i]+[j for j in sorted(h) if basis[j]>>i&1]]
            terms=[t for t in terms if t not in zeros]
            value="false" if not terms else terms[0] if len(terms)==1 else "(xor "+" ".join(terms)+")"
            bits.append("(ite "+value+" #b1 #b0)")
        residuals.append("(concat "+" ".join(bits)+")")
    first=zero
    for j in reversed(range(len(residuals))):
        first=f"(ite (= v{j} {zero}) {first} v{j})"
    definitions=" ".join(f"(v{j} {v})" for j,v in enumerate(residuals))
    tests=" ".join(f"(and (distinct v{j} {zero}) (distinct v{j} first))" for j in range(len(residuals)))
    body="(or "+tests+")"
    if threshold==3:
        second=zero
        for j in reversed(range(len(residuals))):
            second=f"(ite (or (= v{j} {zero}) (= v{j} first)) {second} v{j})"
        # Once the first two independent residuals exist, their four-element
        # span is precisely {0, first, second, first XOR second}.
        tests=" ".join(f"(and (distinct v{j} {zero}) (distinct v{j} first) (distinct v{j} second) (distinct v{j} (bvxor first second)))"
                       for j in range(len(residuals)))
        body=f"(let ((second {second})) (or {tests}))"
    return f"(assert (let ({definitions}) (let ((first {first})) {body})))"


if __name__=="__main__":
    from shared_cubic import load_forms,target_rows
    import time
    for name in ("learn-plane10","learn-plane14","learn-replay10","compare-common","compare-separate"):
        start=time.monotonic()
        result=choose(load_forms(name+".jsonl"),target_rows)
        if result:
            s,r,h,rank=result
            print(name,"dimension",len(s),"row",r,"H rank",len(h),"ideal rank",rank,
                  "augmented",rank+len(s),"seconds",round(time.monotonic()-start,3),flush=True)
        else:
            print(name,"no certificate",flush=True)
