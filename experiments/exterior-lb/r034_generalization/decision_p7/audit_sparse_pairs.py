"""Count obstructions to the row equation from kernel vectors of weight one or two."""
import json
from pathlib import Path
from zipfile import ZipFile
from audit_block_planes import accepts
from compare_check import pairs
from mixed_joint import partners
from quotient_row import images

indices = [[pairs.index((r,2+i)) for i in range(21)] for r in range(2)]


def check(model,rho,lam):
    words = [int(model[i][s],16) for i,s in partners(rho)]
    single = pair = block_failed = False
    for r in range(2):
        forms = [sum((w>>j&1)<<i for i,j in enumerate(indices[r])) for w in words]
        quotient = images(forms)
        blocks = [[b,7+(b+r)%7,14+(r+lam*b)%7] for b in range(7)]
        columns = [sum((w>>k&1)<<j for j,w in enumerate(words)) for k in indices[r]]
        block_failed |= not accepts(columns, blocks)
        seen = {}
        for b in range(7):
            block = [b,7+(b+r)%7,14+(r+lam*b)%7]
            for i,v in enumerate(block):
                col = columns[v]
                a,c = quotient[block[(i+1)%3]],quotient[block[(i+2)%3]]
                residue = tuple(sorted((a,c,a^c))) if a and c and a!=c else ()
                if col==0 and residue:
                    single = True
                if col in seen and seen[col]!=residue:
                    pair = True
                seen[col] = residue
    return single,pair,block_failed


if __name__ == "__main__":
    root = Path("staged47063107401")
    counts = [0]*4
    cross = [0]*4
    for entry in json.loads((root/"manifest.json").read_text()):
        with ZipFile(root/f"{entry['index']}.zip") as z:
            rho = json.loads(z.read("job.json"))["leaf"]["rho"]
            for raw in z.read("models.jsonl").splitlines():
                a,b,blocked = check(json.loads(raw),rho,3)
                counts[int(a)+2*int(b)] += 1
                cross[int(blocked)+2*int(a or b)] += 1
    print("archive pass / singles only / pairs only / both",counts)
    print("archive neither / block only / sparse only / both",cross)
    for line in Path("leaf-10-00-120.jsonl").read_text().splitlines():
        print("source model single, pair, block",check(json.loads(line),10,3))
