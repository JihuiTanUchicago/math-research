"""Select one known violated equality per archived rejected candidate."""
import json
import sys
from pathlib import Path


def representatives(logs):
    selected = set()
    rejected = 0
    for path in logs:
        for line in path.read_text().splitlines():
            if not line.startswith("violated="):
                continue
            batch = [int(x) for x in line.split(" add_masks=")[1].split(",")]
            assert batch and all(0 < q < (1<<23) and q.bit_count()==4 for q in batch)
            if selected.isdisjoint(batch):
                selected.add(max(batch))
            rejected += 1
    return rejected,sorted(selected)


if __name__=="__main__":
    count,seed = representatives(map(Path,sys.argv[2:]))
    Path(sys.argv[1]).write_text(json.dumps(seed)+"\n")
    print(f"archived candidates={count} sufficient blocking coordinates={len(seed)}")
