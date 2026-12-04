import itertools
def pims(cells,d):
    out=[]
    for ch in itertools.product((0,1),repeat=d):
        S=[cells[2*p+ch[p]] for p in range(d)]
        if any(len(set(s[f] for s in S))<d for f in (1,2)): continue
        box=[set(s[f] for s in S) for f in range(3)]
        if all(c in S or not all(c[f] in box[f] for f in range(3)) for c in cells): out.append(ch)
    return out
