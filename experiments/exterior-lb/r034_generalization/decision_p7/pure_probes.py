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


def add_constraints(lines, target, active, pair_index, zeros, full=True, cube=()):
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
    boxes = probes(target, full)
    required = set()
    for (_,y,z,w), digit in zip(sorted(target),cube):
        a,b = digit&1,digit>>1
        for keep, pair in zip((a,b,1^a^b), ((z,w),(y,w),(y,z))):
            if keep:
                required.add(tuple((v,) for v in pair))
    for pair in sorted(required):
        lines.append(f"(assert {nonzero(*pair)})")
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
