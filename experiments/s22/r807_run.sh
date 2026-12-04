#!/bin/bash
# usage: r807_run.sh first last -> exact F_2 check (r807_ffd.py) of types first..last of r807_types.txt, two parts each
for k in $(seq $1 $2); do H=$(sed -n "${k}p" r807_types.txt); \
 python3 r807_ffd.py "$H" 0 2 > r807_out/d5_a_$k.txt 2>&1 & python3 r807_ffd.py "$H" 1 2 > r807_out/d5_b_$k.txt 2>&1; wait; \
 f=$(cat r807_out/d5_a_$k.txt r807_out/d5_b_$k.txt | grep -c FOUND); dn=$(cat r807_out/d5_a_$k.txt r807_out/d5_b_$k.txt | grep -c "^DONE"); \
 echo "type $k F2 found=$f done_parts=$dn H=$H"; done
