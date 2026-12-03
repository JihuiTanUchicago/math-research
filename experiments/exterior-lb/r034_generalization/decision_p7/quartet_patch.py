"""Exact two-sided update inside the four-dimensional space of one missing quartet."""
from itertools import combinations
from row_lift_walk import check, column, indices, masks, reduce_vector, target
from tangent_delta import witness

def patch(forms, q):
    pairs = masks(list(indices(q)),2)
    idx = {m:i for i,m in enumerate(masks(range(23),4))}
    basis = {}
    kernel = []
    for j in range(14):
        for k,m in enumerate(pairs):
            c, s = reduce_vector(column(forms[j^1],m,idx),1<<(6*j+k),basis)
            if c:
                basis[c.bit_length()-1]=c,s
            else:
                kernel.append(s)
    def quadratic(s):
        return sum(((s>>(12*i+k)) & (s>>(12*i+6+5-k)) & 1)
                   for i in range(7) for k in range(6)) % 2
    assert all(pairs[k]|pairs[5-k]==q and not pairs[k]&pairs[5-k] for k in range(6))
    for s in kernel + [a^b for a,b in combinations(kernel,2)]:
        if quadratic(s):
            out=[set(f) for f in forms]
            for k in indices(s):
                out[k//6].symmetric_difference_update([pairs[k%6]])
            return len(kernel),out
    return len(kernel),None

if __name__=='__main__':
    forms=witness()
    for i,t in enumerate(target(3,1)[:4]):
        dim,out=patch(forms,2|t)
        print('index',i,'kernel dimension',dim,'success',out is not None)
        if out:
            check(out,3,112|(1<<i))
            print('partial target mask',112|(1<<i),'verified products',[(sorted(a),sorted(b)) for a,b in zip(out[::2],out[1::2])])
