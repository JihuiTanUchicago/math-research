"""Extract reusable coefficient masks from completed refinement rounds."""
import argparse
import json
from pathlib import Path


def collect(logs):
    selected = set()
    rounds = 0
    for path in logs:
        for line in path.read_text().splitlines():
            if not line.startswith("violated="):
                continue
            count, values = line.split(" add_masks=")
            batch = list(map(int,values.split(",")))
            assert len(set(batch)) == len(batch) <= int(count.split("=")[1])
            assert all(0 < mask < 1<<23 and mask.bit_count()==4 for mask in batch)
            selected.update(batch)
            rounds += 1
    return rounds,sorted(selected)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("logs",type=Path,nargs="+")
    args = parser.parse_args()
    rounds,masks = collect(args.logs)
    args.output.write_text(json.dumps(masks)+"\n")
    print(f"relaxed assignments rejected={rounds} distinct recorded quartets={len(masks)}")
    if masks:
        print("range of highest variable indices",min(x.bit_length()-1 for x in masks),
              max(x.bit_length()-1 for x in masks))
