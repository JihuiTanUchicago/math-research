"""Find two functionals that simultaneously separate three archived spans."""
import json
from pathlib import Path
from shared_cubic import load_forms, separating_plane, target_rows, vertices

sources = ["learn-plane10.jsonl", "learn-plane14.jsonl", "learn-replay10.jsonl"]
forms = [form for source in sources for form in load_forms(source)]
rank, supports = separating_plane(forms, target_rows)
assert len(supports) == 3
print("union image rank", rank, "in ambient dimension 1330")
for support in supports:
    f = set(support)
    syndrome = tuple(len(f & t) % 2 for t in target_rows)
    # Direct multiplication against all 42 forms times every pure variable.
    for form in forms:
        for v in vertices:
            assert sum((m | 1 << v) in f for m in form if not m & (1 << v)) % 2 == 0
    assert any(syndrome)
    print("weight", len(f), "target evaluations", syndrome)
Path("learn-common.json").write_text(json.dumps(supports) + "\n")
