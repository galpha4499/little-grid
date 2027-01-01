#!/bin/bash
set -e
cd /tmp/round-one-assets
render(){ local unit=$1 px=$2 th=$3 samples=$4; shift 4; for rows in "$@"; do local first=${rows%%,*}; if [ -s out/round1_full/${unit}_${first}.png ]; then continue; fi; OPENBLAS_NUM_THREADS=1 ROUND1_THREADS=$th blender -b --factory-startup --python-expr "import sys;sys.argv=['round1_full.py','$unit','/tmp/round-one-assets/out/round1_full/${unit}_${first}.png','$px','$rows','0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15','$samples'];__file__='/tmp/round-one-assets/bake/round1_full.py';exec(compile(open(__file__).read(), __file__, 'exec'))" > out/round1_full/${unit}_${first}.log 2>&1; test -s out/round1_full/${unit}_${first}.png; echo "DONE $unit rows $rows"; tail -4 out/round1_full/${unit}_${first}.log; done; }
render dahir 2.5 4 24 0,1,2 3,4,5 6,7,8 9,10,11 12,13,14 15,16,17 & p0=$!
render sarcher 4 2 28 0,1,2,3,4 5,6,7,8,9 10,11,12,13,14 15,16,17,18,19 & p1=$!
render surya 4 1 28 0,1,2,3,4 5,6,7,8,9 & p2=$!
render parimal 4 1 28 0,1,2,3,4 5,6,7,8,9 & p3=$!
status=0; for p in "$p0" "$p1" "$p2" "$p3"; do wait "$p" || status=1; done
exit "$status"
