"""Partition the archived odd trace into disjoint exact quartet parities."""
from collections import defaultdict
from pathlib import Path
import json
from mixed_joint import slots

groups = defaultdict(list)
trace = next(line for line in Path('leaf-10-00-90-retry.log').read_text().splitlines()
             if line.startswith('mixed_joint_cut '))
for index in json.loads(trace.split(' ', 1)[1]):
    row, triple = slots[index]
    key = row, tuple(v for v in (15, 18, 19) if triple & (1 << v))
    groups[key].append(triple | (1 << row))
old = json.loads(Path('uf-seven.json').read_text())
new = [sorted(group) for _, group in sorted(groups.items())]
assert sum(map(len, new)) == len(set().union(*new)) == 94
Path('column-lift-seed.json').write_text(json.dumps(old + new) + '\n')
print('old supports', len(old), 'new group sizes', list(map(len, new)))
