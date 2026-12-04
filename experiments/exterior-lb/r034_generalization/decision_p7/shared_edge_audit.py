"""Eliminate all other pure edges exactly in the coefficient subsystem at one edge."""
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json

from audit_block_lines import basis
from audit_sparse_pairs import indices
from mixed_joint import partners


def targets(lam):
    edges = {}
    for r in range(2):
        for b in range(7):
            q = (b,7+(r+b)%7,14+(r+lam*b)%7)
            for u,v in combinations(q,2):
                w = next(z for z in q if z not in (u,v))
                edges.setdefault((u,v),[0,0])[r] ^= 1<<w
    return edges


def rejected(model,rho,edges):
    words = [int(model[i][s],16) for i,s in partners(rho)]
    forms = [[sum((w>>k&1)<<j for j,k in enumerate(ix)) for w in words] for ix in indices]
    pencil = [None,*forms,[a^b for a,b in zip(*forms)]]
    used = [0]*4
    for alpha in (1,2,3):
        for f in pencil[alpha]:
            used[alpha] |= f
    cache = {}
    for (u,v),(zero,one) in edges.items():
        bits = (1<<u)|(1<<v)
        alphas = tuple(a for a in (1,2,3) if not (used[a]&bits))[:2]
        if not alphas:
            continue
        if alphas not in cache:
            cache[alphas] = basis(sum(pencil[a][i]<<(21*j) for j,a in enumerate(alphas)) for i in range(rho))
        rhs = sum((0,zero,one,zero^one)[a]<<(21*j) for j,a in enumerate(alphas))
        while rhs:
            pivot = cache[alphas].get(rhs.bit_length())
            if pivot is None:
                return u+2,v+2,alphas
            rhs ^= pivot
    return None


if __name__ == '__main__':
    edges = targets(3)
    root = Path("staged47063107401")
    count = total = 0
    for item in json.loads((root/"manifest.json").read_text()):
        with ZipFile(root/f"{item['index']}.zip") as z:
            rho = json.loads(z.read("job.json"))["leaf"]["rho"]
            for raw in z.read("models.jsonl").splitlines():
                total += 1
                count += rejected(json.loads(raw),rho,edges) is not None
    print("target-incident edges",len(edges),"archive tested",total,"rejected",count)
    for line in Path("leaf-10-00-120-retry.jsonl").read_text().splitlines():
        print("previous individually feasible model, first inconsistent edge",rejected(json.loads(line),10,edges))
