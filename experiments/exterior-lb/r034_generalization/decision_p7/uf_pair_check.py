"""Check polarity and exact factorized SMT expressions by multiplying seven pairs."""
from itertools import combinations
from random import Random
from compare_check import expand, pair_masks, simplifier
from projected_dual import exact_pairing
from uf_translate import generate

def matrix_rank(support):
    basis={}
    for m in pair_masks:
        w=sum(1<<i for i,n in enumerate(pair_masks) if not m&n and m|n in support)
        while w:
            p=w.bit_length()-1
            if p not in basis:
                basis[p]=w
                break
            w^=basis[p]
    return len(basis)

if __name__=="__main__":
    supports=generate()
    print("pair-flattening ranks",[matrix_rank(set(s)) for s in supports])
    rng=Random(193)
    check,close=simplifier()
    pairs=list(combinations(range(23),2))
    tests=0
    for s in supports:
        for _ in range(2):
            words=[[rng.getrandbits(253),rng.getrandbits(253)] for _ in range(7)]
            _,quartic=expand([[hex(x) for x in pair] for pair in words])
            names={side:[["true" if pair[k]>>j&1 else "false" for j in range(253)]
                         for pair in words] for k,side in enumerate("ab")}
            parity=len(quartic.intersection(s))%2
            for rhs in (0,1):
                code=exact_pairing(s,{s[0]} if rhs else set(),pairs,names)
                assert check(code[8:-1])==str(parity==rhs).lower()
                tests+=1
    close()
    print("direct product vs emitted SMT at both RHS values",tests,"passed")
