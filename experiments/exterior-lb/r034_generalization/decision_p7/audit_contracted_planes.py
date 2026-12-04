"""Measure a necessary rank bound on contractions of projected block volumes."""
from collections import Counter
import json
from pathlib import Path
from zipfile import ZipFile

from audit_block_lines import basis
from compare_check import pairs
from mixed_joint import partners
from quotient_row import images


def rank_probe(cols, blocks, bit):
    vectors = []
    for block in blocks:
        triple = [cols[j] for j in block]
        if len(basis(triple)) < 3:
            continue
        pivot = next((v for v in triple if v & bit), None)
        if pivot is None:
            continue
        for v in triple:
            if v != pivot:
                vectors.append(v ^ pivot if v & bit else v)
    return len(basis(vectors)), len(vectors)//2


def measure():
    root = Path('staged47063107401')
    blocks = [[(b,7+(r+b)%7,14+(r+3*b)%7) for b in range(7)] for r in range(2)]
    indices = [[pairs.index((r,j+2)) for j in range(21)] for r in range(2)]
    # The row planes use the canonical quotient coordinates computed by images().
    counts = Counter()
    for entry in json.loads((root/'manifest.json').read_text()):
        with ZipFile(root/f"{entry['index']}.zip") as z:
            rho = json.loads(z.read('job.json'))['leaf']['rho']
            for raw in z.read('models.jsonl').splitlines():
                model = json.loads(raw)
                factors = [int(model[i][s],16) for i,s in partners(rho)]
                first = None
                for r in range(2):
                    forms = [sum((v>>j&1)<<k for k,j in enumerate(indices[r])) for v in factors]
                    cols = images(forms)
                    for k in range(21):
                        rank, active = rank_probe(cols,blocks[r],1<<k)
                        if rank > active:
                            first = (r,k)
                            break
                    if first is not None:
                        break
                counts[first] += 1
    print('total',sum(counts.values()),'first row rejected',sum(n for t,n in counts.items() if t and t[0]==0),
          'second only',sum(n for t,n in counts.items() if t and t[0]==1),'survivors',counts[None])
    print('first detecting quotient coordinate by row', sorted((t,n) for t,n in counts.items() if t))


if __name__ == '__main__':
    measure()
