cd /tmp/bake
for r in 0,1,2,3,4,5,6,7,8,9 10,11,12,13,14,15,16,17,18,19;do python3 bake3.py spear /tmp/full/s_${r%%,*}.png 5 $r 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 28;done
for r in 0,1,2 3,4,5 6,7,8 9,10,11 12,13 14,15 16,17 18,19 20,21;do python3 bake3.py eleph /tmp/full/e_${r%%,*}.png 2.5 $r 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 40;done
