#!/bin/bash
set -e
cd /tmp/qasim-study
render(){ for rows in "$@";do first=${rows%%,*};[[ -s out/round2_full/uqasim_${first}.png ]] && continue || true; OPENBLAS_NUM_THREADS=1 ROUND2_THREADS=2 blender -b --factory-startup --python-expr "import sys;sys.argv=['bake4.py','uqasim','/tmp/qasim-study/out/round2_full/uqasim_${first}.png','2.5','$rows','0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15','24'];__file__='/tmp/qasim-study/bake/bake4.py';exec(compile(open(__file__).read(),__file__,'exec'))" > out/round2_full/uqasim_${first}.log 2>&1;test -s out/round2_full/uqasim_${first}.png;echo "DONE rows $rows";done;}
render 0,1,2,3 4,5,6,7 & p0=$!
render 8,9,10,11 12,13,14,15 & p1=$!
status=0;wait "$p0" || status=1;wait "$p1" || status=1
exit "$status"
