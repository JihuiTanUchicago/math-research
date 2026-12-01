"""Extract and replay a partial pure-column contradiction, without a SAT solver."""
from itertools import combinations


def edges(q):
    return set(combinations(sorted(q),2))


def check():
    pure = [tuple(sorted(e)) for i in range(7)
            for e in [(i,14+3*i%7),(14+3*i%7,7+(i+3)%7)]]
    targets = [{(i,7+(r+i)%7,14+(r+3*i)%7) for i in range(7)} for r in range(2)]
    u,v = 0,12
    chosen = set()
    columns = {(u,v)}
    def witness(r,j,a):
        q = tuple(sorted((*pure[j^1],a)))
        if len(set(q)) != 3 or len(edges(q).intersection(pure)) != 1:
            return None
        return q,int(q in targets[r])
    for j in range(14):
        for a,b in ((u,v),(v,u)):
            options = [w for w in (witness(0,j,a),witness(1,j^1,b)) if w]
            zeros = [q for q,val in options if not val]
            if zeros:
                needed = [min(zeros,key=lambda q:(len(edges(q)-columns),q))]
            else:
                assert len(options)==2 and all(val for q,val in options)
                needed = [q for q,val in options]
            for q in needed:
                chosen.add(q)
                columns.update(edges(q))
    # Replay from the partial dictionary alone. An absent column is unknown.
    fixed_columns = {e: tuple(j for j,pair in enumerate(pure) if pair==e) for e in columns}
    assert not fixed_columns[u,v]
    fixed = {}
    for q in sorted(chosen):
        sources = [(j^1,a) for a in q for j in fixed_columns[tuple(b for b in q if b!=a)]]
        (slot,) = sources
        for r in range(2):
            fixed[r,*slot] = int(q in targets[r])
    ones = []
    for j in range(14):
        for a,b in ((u,v),(v,u)):
            left,right = fixed.get((0,j,a)),fixed.get((1,j^1,b))
            if left == 0 or right == 0:
                continue
            assert left == right == 1
            ones.append((j,a,j^1,b))
    assert ones == [(11,12,10,0)]
    print("singleton triples",len(chosen),"fixed columns",len(columns),"free columns",210-len(columns))
    print("free pure bits",14*(210-len(columns)),"constant-one terms",ones)
    print("fixed columns, indexed by moving pair and nonzero factor indices",sorted(fixed_columns.items()))


if __name__=="__main__":
    check()
