"""Five more citizens for Earth, made from the original citizen model.
  python render_people.py /tmp [1 2 3 4 5]      (bpy 5)
  node pack_people.cjs /tmp
Each person is one sheet of 16 columns and 22 rows: 4 idle poses, 8 walking poses,
then mining, woodcutting, farming and building with 5 poses of 8 bearings each.
Team colours, tools, light and scale are the original's. Only the person changes.
"""
import sys,re
from pathlib import Path
here=Path(__file__).resolve().parent;art=here.parents[1]/'little-front-v7'/'art'
dest=sys.argv[1];who=[int(a) for a in sys.argv[2:]] or [1,2,3,4,5]
src=(art/'render_corps.py').read_text().split("if mode=='artisan':\n catcher()")[0]
def swap(a,b):
 global src
 assert src.count(a)==1,a
 src=src.replace(a,b)
# Headgear, back and build differ. Everything else is the original drawing.
i=src.index('   if work and not farm:\n');j=src.index('  hand=V((1.32');src=src[:i]+'   headgear(work,farm,woodcut,build)\n'+src[j:]
i=src.index('  block(0,-1.61,1.69');j=src.index('  tube(0,0,5.32');src=src[:i]+'  back()\n'+src[j:]
swap('profile((0,0,-.59),2.23,1.41,6.72,team','profile((0,0,-.59),2.23*P["wide"],1.41*P["wide"],6.72,team')
src=src.replace('ivory,.78,1.08,True','shirt,.78,1.08,True').replace('1.04,1.18,1.98,ivory','1.04,1.18,1.98,shirt')
src=src.replace("Path(__file__).parent","ART")
sys.argv=[str(art/'render_corps.py'),'--',dest,'artisan'];ART=art;__file__=str(art/'render_corps.py')
exec(src)
C.samples=10
PEOPLE={
 # A woman in a head scarf, with a satchel
 1:dict(skin='8a5535',skin2='a96c45',hair='2a1c18',shirt='d9c9a6',legs='5b4a3c',wide=.9,top='scarf',back='satchel'),
 # A stout, bearded man in a flat cap
 2:dict(skin='c08058',skin2='e2a87c',hair='7a4322',shirt='b9b3a4',legs='4a4a3c',wide=1.2,top='cap',beard=1,back='roll'),
 # Bare-headed, dark hair, rolled sleeves, braces
 3:dict(skin='6b4028',skin2='85523a',hair='17120f',shirt='85523a',legs='39434d',wide=1,top='bare',back='none'),
 # An older man with grey hair and a moustache
 4:dict(skin='b98562',skin2='e6b592',hair='b9b8b2',shirt='efe6d0',legs='6a5a44',wide=1.06,top='bald',beard=2,back='pack'),
 # A woman with a long tied tail of hair under a wide pale hat
 5:dict(skin='c78f63',skin2='eab685',hair='5a2f1a',shirt='c9a88a',legs='43505a',wide=.88,top='brim',back='basket'),
}
def headgear(work,farm,woodcut,build):
 t=P['top']
 if P.get('beard')==1:pill((0,1.05,-.35),1.08,.72,1.5,hair,.8)
 if P.get('beard')==2:pack((0,1.52,.62),1.25,.3,.34,hair)
 if t in('scarf','brim'):
  # Hair falls down the back
  pill((0,-1.25,-1.35),.78 if t=='scarf' else .62,.6,3.1,hair,.8)
 if work and (woodcut and t in('bare','bald') or build and t in('cap','bald') or not(farm or woodcut or build) and t in('bare','cap')):
  # Jobs that need a hard hat
  h=orange if build else team if woodcut else gold
  tube(0,.25,2.22,1.98,.23,h);g.dome(0,0,2.4,1.74,h,.82,20,6);block(0,0,3.46,.49,2.25,.45,h)
  # Folded lip and a dark base separate the hard hat from the face.
  tube(0,0,2.06,1.73,.18,umber)
  block(0,1.84,2.19,2.48,1.3,.25,h)
  return
 if t=='scarf':
  g.dome(0,-.08,1.75,1.78,team,1.02,18,6);tube(0,-.05,1.68,1.8,.42,light);pill((-.48,-1.75,1.1),.88,.67,1.23,team)
  # Two cloth tails gathered behind the ear.
  rod((-.48,-1.83,1.54),(-1.55,-2.15,-.32),.38,team,1.24,.65,True)
  rod((-.45,-1.82,1.47),(-.04,-2.24,.15),.32,light,.85,.6,True)
 elif t=='cap':
  tube(0,0,2.07,1.77,.44,umber)
  pill((0,1.72,2.11),1.55,1.04,.34,umber)
  with local(0,.19,2.34,rx=-9):
   pill((0,0,0),2.04,2.13,1.16,sand,.83)
   tube(0,0,1.1,.32,.15,umber)
 elif t=='bare':
  g.dome(0,-.12,1.95,1.66,hair,.95,18,6);pill((0,.72,2.55),1.2,.8,.95,hair,.8)
  tube(0,0,2.0,1.7,.43,team)
  # A high curl and two lower locks keep the outline asymmetric.
  for x,y,z,r in ((-.68,.42,2.83,.85),(.6,.62,2.69,.72),(.92,-.44,2.4,.62)):
   pill((x,y,z),r,.85,1.19,hair)
  pill((0,-1.55,1.8),.78,.58,.84,team)
 elif t=='bald':
  for s in(-1,1):pill((s*1.15,-.35,1.0),.5,.85,1.35,hair)
  g.dome(0,.05,2.0,1.4,skin2,1,18,6)
  pill((0,-1,1.47),1.61,.91,1.26,hair)
  for s in (-1,1):
   pill((s*1.28,-.4,1.73),.49,.98,1.17,hair)
 else:
  tube(0,0,2.14,3.06,.2,sand,3.14)
  tube(0,0,2.31,3.14,.36,ivory,2.28);tube(0,0,2.45,1.75,1.05,ivory,1.35);tube(0,0,2.57,1.8,.56,team,1.63)
  tube(0,0,3.45,1.36,.2,ivory,1.13)
  rod((0,-1.3,.2),(.66,-1.96,-2.45),.52,hair,.75,1,True)
  pill((.56,-1.93,-2),.54,.44,.55,sand)
def back():
 b=P['back']
 if b=='pack' or b=='roll':
  block(0,-1.61,1.69,3.35,1.67,3.16,umber)
  if b=='pack':block(0,-1.94,1.96,3.14,1.58,2.66,moss)
  block(0,-2.2,3.61,3.37,1.03,1.08,team)
  if b=='roll':
   tube(-2.36,-2.38,2.55,1.02,4.72,sand,axis='x')
   for side in (-1,1):
    tube(side*1.33-.2,-2.38,2.55,1.08,.4,umber,axis='x')
    tube(side*2.36-.06,-2.38,2.55,.62,.12,umber,axis='x')
  else:
   block(0,-2.71,2.12,2.42,.84,1.71,sand)
   block(0,-2.84,3.23,2.61,.97,.52,umber)
   block(0,-3.34,2.95,.58,.14,.58,buckle)
 elif b=='satchel':
  rod((-1.5,1.1,.9),(1.5,.9,5.4),.26,umber);rod((1.5,.9,5.4),(-1.4,-1.5,1.2),.26,umber)
  block(-2.05,-.7,-.7,1.1,2.4,2.1,umber);block(-2.35,-.7,.7,.9,2.5,.7,sand)
  block(-2.78,-.7,.21,.23,.63,1.07,umber)
  block(-2.91,-.7,.38,.1,.5,.46,buckle)
 elif b=='basket':
  tube(0,-2.1,1.5,1.35,2.9,sand,1.75);tube(0,-2.1,4.2,1.8,.35,umber)
  tube(0,-2.1,4.52,1.45,.08,umber)
  for i in range(3):
   tube(0,-2.1,1.81+.82*i,1.48+.115*i,.23,umber)
  for i in range(8):
   a=i*pi/4
   rod((1.35*cos(a),-2.1+1.35*sin(a),1.63),(1.74*cos(a),-2.1+1.74*sin(a),4.19),.11,sand)
 if b!='satchel':
  for s in(-1,1):rod((s*1.21,1.24,1.18),(s*1.68,.86,5.44),.23,umber);rod((s*1.68,.86,5.44),(s*1.29,-1.33,4.13),.24,umber)
  # Pale metal clasps frame the nation-coloured cloth without covering it.
  for side in (-1,1):
   block(side*1.36,1.23,2.35,.53,.3,.45,buckle)
ROWS=list(range(4))+list(range(4,20,2))+[20+10*j+p for j in range(4) for p in range(0,10,2)]
for n in who:
 P=PEOPLE[n]
 for ob in list(S.collection.objects):
  if ob.name.startswith('artisan'):D.objects.remove(ob) if 'D' in globals() and hasattr(D,'objects') else bpy.data.objects.remove(ob)
 skin=solid(P['skin']);skin2=solid(P['skin2']);hair=solid(P['hair']);shirt=solid(P['shirt']);shade=solid(P['legs']);slate=solid(P['legs'])
 if n==who[0]:catcher()
 cellno=0
 for row in ROWS:
  g=Mesh();civilian(row);views=16 if row<20 else 8
  link('artisan',[((((cellno+i)%16)+.5)*36,((cellno+i)//16)*32+24,-i*360/views,1.16*P.get('tall',1)) for i in range(views)]);cellno+=views
 camera(288,352,576,704,2,'people%d.png'%n,True)
 print('person',n,flush=True)
