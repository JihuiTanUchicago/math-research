"""Pack selected off-target coefficients along the fourth coordinate."""
from collections import defaultdict
from itertools import combinations
from heapq import heapify, heappop, heappush


class PackedQuartets:
    def __init__(self, n, names, pair_index, zeros, order="greedy"):
        self.n, self.names, self.index, self.zeros = n, names, pair_index, zeros
        self.order = order
        self.zero = f"(_ bv0 {n})"

    def definitions(self):
        lines = []
        for side, rows in self.names.items():
            for i,row in enumerate(rows):
                for v in range(self.n):
                    bits = []
                    for m in reversed(range(self.n)):
                        name = None if v==m else row[self.index[tuple(sorted((v,m)))]]
                        bits.append("#b0" if name is None or name in self.zeros else f"(ite {name} #b1 #b0)")
                    lines.append(f"(define-fun vec_{side}{i}_{v} () (_ BitVec {self.n}) (concat {' '.join(bits)}))")
        return lines

    def groups(self, masks):
        groups = defaultdict(int)
        available = defaultdict(set)
        quads = {}
        for mask in masks:
            q = tuple(v for v in range(self.n) if mask>>v&1)
            if self.order == "prefix":
                groups[q[:3]] |= 1<<q[3]
                continue
            quads[mask] = q
            for triple in combinations(q,3):
                available[triple].add(mask)
        # Assign each equality once, allowing any of its four triples to own it.
        heap = [(-len(bucket),t) for t,bucket in available.items()]
        heapify(heap)
        while heap:
            neg_size,triple = heappop(heap)
            bucket = available[triple]
            if not bucket:
                continue
            if len(bucket) != -neg_size:
                heappush(heap,(-len(bucket),triple))
                continue
            for mask in sorted(bucket):
                q = quads[mask]
                lane = next(v for v in q if v not in triple)
                groups[triple] |= 1<<lane
                for t in combinations(q,3):
                    available[t].remove(mask)
        return groups

    def assertions(self, masks):
        groups = self.groups(masks)
        lines = []
        for triple, lanes in groups.items():
            terms = []
            for x,y in combinations(triple,2):
                v = next(t for t in triple if t not in (x,y))
                for side,mate in (("a","b"),("b","a")):
                    for i,row in enumerate(self.names[side]):
                        scalar = row[self.index[x,y]]
                        if scalar not in self.zeros:
                            terms.append(f"(ite {scalar} vec_{mate}{i}_{v} {self.zero})")
            summed = "(bvxor "+" ".join(terms)+")" if len(terms)>1 else next(iter(terms),self.zero)
            lines.append(f"(assert (= (bvand (_ bv{lanes} {self.n}) {summed}) {self.zero}))")
        return lines
