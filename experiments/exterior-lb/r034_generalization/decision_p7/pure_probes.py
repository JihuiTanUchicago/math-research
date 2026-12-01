"""Necessary pure-coefficient constraints from three-dimensional projections."""
from itertools import combinations, product


def probes(target, full=True):
    # Each block contains coordinate functionals with the same image.
    boxes = set()
    for _, y, z, w in target:
        triple = (y,z,w)
        point = tuple((v,) for v in triple)
        boxes.add(point)
        for i,v in enumerate(triple):
            others = [u for u in range(2+7*i, 9+7*i) if u != v]
            for size in range(1, 7 if full else 2):
                for extra in combinations(others,size):
                    box = list(point)
                    box[i] = tuple(sorted((v, *extra)))
                    boxes.add(tuple(box))
    return sorted(boxes)


def add_constraints(lines, target, active, pair_index, zeros, full=True, cube=(), dual=False):
    spans = {}
    def nonzero(left,right):
        key = (left,right)
        if key in spans:
            return spans[key]
        entries = []
        for factor in active:
            terms = [factor[pair_index[a,b]] for a,b in product(left,right)
                     if factor[pair_index[a,b]] not in zeros]
            if terms:
                entries.append(terms[0] if len(terms)==1 else "(xor "+" ".join(terms)+")")
        name = f"purecol{len(spans)}"
        value = "(or "+" ".join(entries)+")" if entries else "false"
        lines.append(f"(define-fun {name} () Bool {value})")
        spans[key] = name
        return name
    required = set()
    for (_,y,z,w), digit in zip(sorted(target),cube):
        a,b = digit&1,digit>>1
        for keep, pair in zip((a,b,1^a^b), ((z,w),(y,w),(y,z))):
            if keep:
                required.add(tuple((v,) for v in pair))
    for pair in sorted(required):
        lines.append(f"(assert {nonzero(*pair)})")
    if dual:
        assert full
        gates = selectors = 0
        for _, *triple in sorted(target):
            for axis,anchor in enumerate(triple):
                a,b = [v for v in triple if v != anchor]
                opposite = ((a,), (b,))
                if opposite in required:
                    continue
                guard = nonzero(*opposite)
                terms = [[] for _ in range(7)]
                for neighbor in (a,b):
                    for row in active:
                        coeffs = [row[pair_index[tuple(sorted((v, neighbor)))]] for v in range(2+7*axis,9+7*axis)]
                        if all(x in zeros for x in coeffs):
                            continue
                        name = f"dual{selectors}"
                        selectors += 1
                        lines.append(f"(declare-const {name} Bool)")
                        for t,x in enumerate(coeffs):
                            if x not in zeros:
                                terms[t].append(f"(and {name} {x})")
                for t, ts in enumerate(terms):
                    dot = "(xor " + " ".join(ts) + ")" if len(ts)>1 else next(iter(ts),"false")
                    if t != (anchor-2)%7:
                        dot = "(not "+dot+")"
                    lines.append(f"(assert (or {guard} {dot}))")
                    gates += 1
        print(f"dual probe equations={gates} selectors={selectors}",flush=True)
        return gates,len(spans)
    boxes = probes(target, full)
    retained = 0
    for box in boxes:
        pairs = list(combinations(box,2))
        if any(pair in required for pair in pairs):
            continue
        retained += 1
        terms=[nonzero(a,b) for a,b in pairs]
        lines.append("(assert (or "+" ".join(terms)+"))")
    print(f"forced pure columns={len(required)} residual boxes={retained}",flush=True)
    return len(boxes),len(spans)
