"""Release arbitrary partner factors after one targeted quadratic change."""
from pathlib import Path

from row_lift_walk import check, column, indices, masks, target
from tangent_delta import witness
from verify import verify

PAIRS = masks(range(23), 2)
INDEX = {m:j for j,m in enumerate(masks(range(23),4))}

def insert(cols, basis):
    for col in cols:
        while col:
            k = col.bit_length()-1
            if k not in basis:
                basis[k] = col
                break
            col ^= basis[k]

def member(col, basis):
    while col and col.bit_length()-1 in basis:
        col ^= basis[col.bit_length()-1]
    return not col

def recover(forms, fixed, rhs):
    from row_lift_walk import eliminate, reduce_vector
    basis, _ = eliminate([forms[j] for j in fixed], PAIRS, INDEX)
    val, label = reduce_vector(rhs, 0, basis)
    assert val == 0
    out = [set(f) for f in forms]
    for k in indices(label):
        i,j = divmod(k,len(PAIRS))
        out[fixed[i]^1].symmetric_difference_update([PAIRS[j]])
    return out

def main():
    forms = witness()
    check(forms,3,112)
    cols = [[column(f,m,INDEX) for m in PAIRS] for f in forms]
    residuals = [2|t for t in target(3,1)[:4]]
    hits = {k:False for k in range(1,16)}
    trials = 0
    choices = [m for m in PAIRS if any(m&q==m for q in residuals)]
    changes = {m:[column({m},p,INDEX) for p in PAIRS] for m in choices}
    masks_to_test = sorted(hits, key=int.bit_count,reverse=True)
    for slot in range(7):
        others = [i for i in range(7) if i !=slot]
        def walk(k,basis,fixed):
            nonlocal trials
            if k<len(others):
                for j in [2*others[k],2*others[k]+1]:
                    b = basis.copy()
                    insert(cols[j], b)
                    walk(k+1,b,fixed+[j])
                return
            for j in [2*slot,2*slot+1]:
                for m in choices:
                    # No newly covered quartet can be created unless it contains m
                    # or an unchanged fixed factor has a nonzero column there.
                    # All four missing coordinates annihilate every original column.
                    available = sum(1<<i for i,q in enumerate(residuals) if q&m==m)
                    if not available:
                        continue
                    b = basis.copy()
                    insert((u^v for u,v in zip(cols[j],changes[m])),b)
                    shift = column(forms[j^1],m,INDEX)
                    trials += 1
                    for sub in masks_to_test:
                        if sub & ~available or hits[sub]:
                            continue
                        rhs = shift
                        for i in indices(sub):
                            rhs ^= 1 << INDEX[residuals[i]]
                        if not member(rhs,b):
                            continue
                        edited = [set(f) for f in forms]
                        edited[j].symmetric_difference_update([m])
                        out = recover(edited,fixed+[j],rhs)
                        check(out,3,112|sub)
                        hits[sub]=True
                        print('partial target mask',112|sub,'verified products',
                              [(sorted(a),sorted(bf)) for a,bf in zip(out[::2],out[1::2])],flush=True)
                        if sub==15:
                            path=Path('tangent-full.log')
                            path.write_text('Verified SAT witness: '+repr([(sorted(a),sorted(bf)) for a,bf in zip(out[::2],out[1::2])])+'\n')
                            verify(path,3)
                            return
        walk(0,{},[])
    print('tested affine spaces',trials,'added masks found',[s for s,ok in hits.items() if ok])

if __name__=='__main__':
    main()
