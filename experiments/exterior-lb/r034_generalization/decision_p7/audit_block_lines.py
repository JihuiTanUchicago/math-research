"""Check two-block subspaces exhaustively and measure detection on saved models."""
import itertools
import json
from pathlib import Path
from zipfile import ZipFile

from compare_check import pairs
from mixed_joint import partners


def basis(vectors):
    rows = {}
    for v in vectors:
        while v:
            pivot = v.bit_length()
            if pivot not in rows:
                rows[pivot] = v
                break
            v ^= rows[pivot]
    return rows


def accepts(cols, blocks):
    for block in blocks:
        nonzero = {cols[i] for i in block} - {0}
        if not nonzero:
            return False
        if len(nonzero) == 1:
            other = [c for i,c in enumerate(cols) if i not in block]
            if len(basis(other)) == len(basis(other + list(nonzero))):
                return False
    return True


def tiny(test=accepts):
    # Enumerate W via unique reduced row-echelon bases, lowest bit pivots.
    total = valid = rejected = 0
    blocks = ((0,1,2),(3,4,5))
    perms = [p for b in blocks for p in itertools.permutations(b)]
    for r in range(7):
        for pivots in itertools.combinations(range(6),r):
            free = [(j,k) for j,p in enumerate(pivots) for k in range(p+1,6) if k not in pivots]
            for mask in range(1<<len(free)):
                W = [1<<p for p in pivots]
                for h,(j,k) in enumerate(free):
                    W[j] |= ((mask>>h)&1)<<k
                vanishes = all(sum((x>>i & y>>j & z>>k & 1) for i,j,k in perms)%2==0
                               for x,y,z in itertools.combinations(W,3))
                L = list(basis(v for v in range(64) if all((v&w).bit_count()%2==0 for w in W)).values())
                cols = [sum((v>>k&1)<<j for j,v in enumerate(L)) for k in range(6)]
                passed = test(cols,blocks)
                assert passed or not vanishes
                total += 1
                valid += vanishes
                rejected += not passed
    print("two-block subspaces",total,"vanishing",valid,"rejected",rejected,"false exclusions",0)


def archived(test=accepts):
    root = Path("staged47063107401")
    ix = [[pairs.index((r,k+2)) for k in range(21)] for r in range(2)]
    blocks = [[(b,7+(b+r)%7,14+(3*b+r)%7) for b in range(7)] for r in range(2)]
    counts = [0]*4
    zero = 0
    for art in json.loads((root/"manifest.json").read_text()):
        with ZipFile(root/f"{art['index']}.zip") as z:
            rho = json.loads(z.read("job.json"))["leaf"]["rho"]
            for raw in z.read("models.jsonl").splitlines():
                model = json.loads(raw)
                words = [int(model[i][m],16) for i,m in partners(rho)]
                failed = 0
                has_zero = False
                for r in range(2):
                    cols = [sum((w>>k&1)<<i for i,w in enumerate(words)) for k in ix[r]]
                    has_zero |= any(not any(cols[i] for i in b) for b in blocks[r])
                    failed |= (not test(cols,blocks[r]))<<r
                counts[failed] += 1
                zero += has_zero
    print("archived models",sum(counts),"pass both / fail first only / second only / both",counts)
    print("zero-block rejections",zero,"additional nonzero-block rejections",sum(counts[1:])-zero)


if __name__ == "__main__":
    tiny()
    archived()
