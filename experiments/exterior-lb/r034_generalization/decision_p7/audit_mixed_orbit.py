"""Evaluate each transported probe directly on target and archived assignments."""
import json
from itertools import permutations
from pathlib import Path
from zipfile import ZipFile
from compare_check import pairs
from mixed_joint import partners
from mixed_orbit import orbit


def prepare(lam):
    probes = []
    for r,ds in orbit(lam):
        x,y,z = ds
        quads = [(2+b,9+(r+b)%7,16+(r+lam*b)%7) for b in range(7)]
        value = sum((x>>i & y>>j & z>>k & 1) for B in quads for i,j,k in permutations(B))%2
        if value != 1:
            raise ValueError((r,ds))
        probes.append([sum(1<<pairs.index((r,k)) for k in range(2,23) if d>>k&1) for d in ds])
    return probes


def hits(probes,raw,rho):
    model = json.loads(raw)
    words = [int(model[i][s],16) for i,s in partners(rho)]
    return [j for j,ds in enumerate(probes) if all((w&d).bit_count()%2==0 for w in words for d in ds)]


if __name__ == '__main__':
    for lam in (2,3):
        probes = prepare(lam)
        assert len({tuple(t) for t in probes}) == 14
        print("lambda",lam,"distinct directly validated probes",len(probes))
    source = Path("leaf-10-00-120.jsonl").read_text().splitlines()[0]
    rejected = hits(probes,source,10)
    assert 0 in rejected
    print("source model rejected by probe indices",rejected)
    count = total = 0
    root = Path("staged47063107401")
    for entry in json.loads((root/"manifest.json").read_text()):
        with ZipFile(root/f"{entry['index']}.zip") as z:
            rho = json.loads(z.read("job.json"))["leaf"]["rho"]
            for raw in z.read("models.jsonl").splitlines():
                total += 1
                count += bool(hits(probes,raw,rho))
    print("prior trajectory",total,"rejected",count)
