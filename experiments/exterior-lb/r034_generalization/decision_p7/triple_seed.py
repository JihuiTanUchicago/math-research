"""Activate exact quartet equations mentioned by the shortest three-variable cores."""
import json
from pathlib import Path
seed=json.loads(Path('patch-slice.json').read_text())
previous={tuple(s) for s in seed}
qs=set()
for f in Path('triple-cores').glob('*.json'):
    core=json.loads(f.read_text())
    if len(core)<=20: qs.update(core)
new=sorted(q for q in qs if (q,) not in previous)
seed.extend([q] for q in new)
Path('triple-seed.json').write_text(json.dumps(seed)+'\n')
print('additional exact coordinate equations',len(new))
