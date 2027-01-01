#!/bin/bash
set -e
cd /tmp/umayyad-round2
mkdir -p out/round2_full
render(){ local u=$1 px=$2 th=$3 samples=$4; shift 4; for rows in "$@"; do local first=${rows%%,*};if [ -s out/round2_full/${u}_${first}.png ];then continue;fi; OPENBLAS_NUM_THREADS=1 ROUND2_THREADS=$th blender -b --factory-startup --python-expr "import sys;sys.argv=['bake4.py','$u','/tmp/umayyad-round2/out/round2_full/${u}_${first}.png','$px','$rows','0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15','$samples'];__file__='/tmp/umayyad-round2/bake/bake4.py';exec(compile(open(__file__).read(), __file__, 'exec'))" > out/round2_full/${u}_${first}.log 2>&1;test -s out/round2_full/${u}_${first}.png;echo "DONE $u rows $rows";done; }
render uspear 3 2 24 0,1,2,3,4,5 6,7,8,9,10,11 12,13,14,15,16,17 & p0=$!
render uarcher 3 2 24 0,1,2,3,4,5 6,7,8,9,10,11 12,13,14,15,16,17 & p1=$!
render uhorse 2.5 2 24 0,1,2,3 4,5,6,7 8,9,10,11 12,13,14,15 & p2=$!
render ucamel 2.5 2 24 0,1,2,3 4,5,6,7 8,9,10,11 12,13,14,15 & p3=$!
render usiege 2 1 20 0,1 2,3 4,5 6,7 & p4=$!
status=0;for p in "$p0" "$p1" "$p2" "$p3" "$p4";do wait "$p" || status=1;done
exit "$status"
