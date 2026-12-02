"""One exact four-form contraction in the original factor variables."""
from itertools import combinations


def pairing_indices(a,b,pair_index):
    # Includes the two row coordinates when a direction uses them.
    return [i for (u,v),i in pair_index.items()
            if ((a>>u & b>>v) ^ (a>>v & b>>u)) & 1]


def xor(bits):
    if not bits:
        return "false"
    if len(bits)==1:
        return bits[0]
    return "(xor "+" ".join(bits)+")"


def expression(directions,names,pair_index,zeros):
    """Return a bit-vector with bit j equal to evaluation on (a,b,c,e_j)."""
    n=max(max(edge) for edge in pair_index)+1
    zero=f"(_ bv0 {n})"
    summands=[]
    for j,c in enumerate(directions):
        a,b=(directions[(j+k)%3] for k in (1,2))
        ab=pairing_indices(a,b,pair_index)
        cu=[pairing_indices(c,1<<u,pair_index) for u in reversed(range(n))]
        for left,right in zip(names["a"],names["b"]):
            for scalar,vector in ((left,right),(right,left)):
                bits=[scalar[i] for i in ab if scalar[i] not in zeros]
                if not bits:
                    continue
                coords=[xor([vector[i] for i in indices if vector[i] not in zeros])
                        for indices in cu]
                if all(bit=="false" for bit in coords):
                    continue
                value="(concat "+" ".join("(ite "+bit+" #b1 #b0)" for bit in coords)+")"
                summands.append("(ite "+xor(bits)+" "+value+" "+zero+")")
    if not summands:
        return zero
    if len(summands)==1:
        return summands[0]
    return "(bvxor "+" ".join(summands)+")"


def emit(directions,support,rows,names,pair_index,zeros):
    syndrome=sum(((len(set(support)&t)%2)<<r) for r,t in enumerate(rows))
    assert syndrome
    return "(assert (= "+expression(directions,names,pair_index,zeros)+f" (_ bv{syndrome} 23)))"
