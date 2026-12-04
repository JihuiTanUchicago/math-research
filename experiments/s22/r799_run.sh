#!/bin/bash
# usage: r799_run.sh p first last  -> exact F_p check of supports first..last of r799_supports.txt (both parts in parallel)
p=$1; for k in $(seq $2 $3); do H=$(sed -n "${k}p" r799_supports.txt | sed 's/\] .*/]/'); \
 python3 r799_ff.py $p "$H" 0 2 > /tmp/ff_a.txt 2>&1 & python3 r799_ff.py $p "$H" 1 2 > /tmp/ff_b.txt 2>&1; wait; \
 f=$(cat /tmp/ff_a.txt /tmp/ff_b.txt | grep -c FOUND); s=$(cat /tmp/ff_a.txt /tmp/ff_b.txt | grep "^DONE" | awk '{s+=$11} END{print s}'); \
 echo "support $k p=$p found=$f skipped=$s H=$H"; done
