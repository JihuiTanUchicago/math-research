#!/bin/bash
# r332b.sh p total timeout : all splits r1>=r2>=r3 of total
p=$1; T=$2; TL=$3
for r1 in $(seq $T -1 0); do for r2 in $(seq $r1 -1 0); do r3=$((T-r1-r2)); if [ $r3 -ge 0 ] && [ $r3 -le $r2 ]; then
 python3 r332.py $p $r1 $r2 $r3 sat/r332_${p}_${r1}${r2}${r3}.cnf
 res=$(sat/cdcl sat/r332_${p}_${r1}${r2}${r3}.cnf $TL > sat/r332_${p}_${r1}${r2}${r3}.out; grep "^s " sat/r332_${p}_${r1}${r2}${r3}.out)
 echo "p=$p ranks ($r1,$r2,$r3): $res $(grep '^c conf' sat/r332_${p}_${r1}${r2}${r3}.out | cut -c1-40)"
fi; done; done
