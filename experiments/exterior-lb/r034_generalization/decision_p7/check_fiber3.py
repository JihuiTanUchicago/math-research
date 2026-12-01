"""Direct certificate from singleton cubic coefficients. No solver or encoder imports."""
from collections import defaultdict
from itertools import combinations


def main():
    pure = []
    for b in range(7):
        pure.extend([frozenset((b,14+3*b%7)),frozenset((14+3*b%7,7+(b+3)%7))])
    target = [{frozenset((b,7+(r+b)%7,14+(r+3*b)%7)) for b in range(7)} for r in range(2)]
    sources = defaultdict(list)
    for j in range(14):
        for v in range(21):
            triple = pure[j^1] | {v}
            if len(triple)==3:
                sources[triple].append((j,v))
    fixed = [{slots[0]: int(triple in target[r]) for triple,slots in sources.items()
              if len(slots)==1} for r in range(2)]
    print("cubic image dimension from disjoint nonempty equation supports:",len(sources))
    for i in range(7):
        u,v=i,7+(i+5)%7
        assert {u,v} not in pure
        ones=[]
        for j in range(14):
            for a,b in [(u,v),(v,u)]:
                x,y=fixed[0].get((j,a)), fixed[1].get((j^1,b))
                if x==0 or y==0: continue
                assert x==y==1
                ones.append((j,a,j^1,b))
        assert len(ones)==1
        print("off-target pair",(u,v),"unique forced product",ones[0])


if __name__=="__main__":
    main()
