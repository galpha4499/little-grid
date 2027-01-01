cd /tmp/bake
for r in 0,1,2 3,4,5 6,7,8 9,10,11 12,13,14 15,16,17;do python3 bake3.py eleph /tmp/full/e_${r%%,*}.png 2.5 $r 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 28;done
