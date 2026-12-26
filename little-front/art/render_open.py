# Art for the open-map game (v7). Shares every model and material with render.py.
#   python render_open.py land|men|ships|build OUTDIR [samples] [scale]
import sys,os
JOB=sys.argv[1];sys.argv[1]='shared'
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'render.py')).read())
job=JOB;SC=float(sys.argv[4]) if len(sys.argv)>4 else 0
# ---------------------------------------------------------------- the map, mirrored about y=800
WW,WH=1400,1600
def mir(q):return q+[(a,1600-b,*r) for a,b,*r in q]
WOODS=mir([(255,1285,72,42),(705,1435,84,44),(330,1075,92,42),(815,1070,62,40),(85,1010,66,50),(655,945,58,28),(60,1470,58,60),(900,1470,48,50)])+[(1185,770,26,20)]
HILLS=mir([(665,1235,58,34),(125,1180,56,36),(885,1285,46,32),(455,935,54,28)])+[(1285,770,24,17)]
OILS=mir([(385,1185),(790,1185),(60,1330),(560,1075),(960,1395)])+[(1260,845)]
RIGS=mir([(1160,1130),(1130,1440)])
RARE=mir([(270,1185),(745,985),(945,1180),(470,1500)])+[(1215,840)]
ISLE=(1240,805,104,84);ISLETS=mir([(1340,1190,26,28),(1200,1300,17,19),(1355,1480,30,34)])
BR=[190,530,860]
def coast(y):d=np.asarray(y,float)-800;return 985+45*np.cos(d*.0085)+18*np.cos(d*.021)+8*np.cos(d*.047)
def river(a):return 800+7*np.sin(np.asarray(a,float)*.021)+3*np.sin(np.asarray(a,float)*.05)
def rwidth(a):a=np.asarray(a,float);return 25+3*np.cos(a*.03)+np.maximum(0,(a-940)*.3)
def ell(X,Y,q):return np.sqrt(((X-q[0])/q[2])**2+((Y-q[1])/q[3])**2)
if job=='mask':
    X,Y=np.meshgrid(np.arange(140)*10+5.,np.arange(160)*10+5.);M=np.zeros(X.shape,int)
    M[(X>coast(Y))|((np.abs(Y-river(X))<rwidth(X))&(X<coast(Y)+5))]=1
    M[ell(X,Y,ISLE)<1]=0
    for q in ISLETS:M[ell(X,Y,q)<1.1]=3
    for b in BR:M[(abs(X-b)<=20)&(abs(Y-800)<48)]=0
    for q in WOODS:M[(ell(X,Y,q)<1)&(M==0)]=2
    for q in HILLS:M[(ell(X,Y+8,q)<1.05)&(M==0)]=3
    s=''.join(map(str,M.ravel()));o='';i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j]==s[i]:j+=1
        o+='abcd'[int(s[i])]+(str(j-i) if j-i>1 else '');i=j
    import json
    open(out+'/map.js','w').write("const MAP='"+o+"',WOODS="+json.dumps(WOODS)+",HILLS="+json.dumps(HILLS)+",OILS="+json.dumps(OILS)+",RIGS="+json.dumps(RIGS)+",RARE="+json.dumps(RARE)+"\n");print(len(o))
# ---------------------------------------------------------------- moving things: eight headings, two nations
def citizen_c(g,c,c2):
    for d in (-1,1):g.box(d*1.5,d*1.3,0,2.2,2.6,6.4,mat('5a5136'))
    g.box(0,0,6,6.4,4.4,7,c,.85);g.dome(0,0,13.2,2.5,mat('d9a77c',vary=0),1.2,12,5);g.cyl(0,0,15,4,.7,mat('d8b86a'),n=14);g.dome(0,0,15.4,2.4,mat('d8b86a'),.8,12,4);g.cyl(4,3,1,.45,15,wood,n=6);g.box(4,3,14.5,1.2,6,1.4,steel2)
def general_c(g,c,c2):
    truck_c(g,c,c2,'atgm');g.box(0,-4,8,10,9,5,c2);flagpole(g,-3,-6,10,0 if c is TEAM[0][0] or c is HULL[0] else 1,20);g.cyl(3,-2,13,.3,12,dark,n=6)
def van_c(g,c,c2):
    truck_c(g,c,c2,'truck');
    for x,y,m in ((-3,-9,brick),(3,-8,gold),(-3,-2,green),(3,-1,brick2)):g.box(x,y,12,5,6,6,m)
MEN=['citizen','troops','atgm','scout','tank','heavy','gun','mlrs','sam','truck','general','van','heli']
SHIPS=['transport','boat','destroyer','sub','carrier']
def yaw(h,t):return -h*45
if job in('men','ships'):
    catcher();g=Mesh();L=MEN if job=='men' else SHIPS;cell=62 if job=='men' else 108;N=len(L)
    for t in (0,1):
        for h in range(8):
            for i,k in enumerate(L):
                k2=.92 if k=='heli' else 1.3 if k in('citizen','troops') else 1.05 if job=='men' else .8 if k=='carrier' else 1.05
                at(g,i*cell+cell/2,(t*8+h)*cell+cell/2+4,yaw(h,t),k2);c,c2=HULL[t],TEAM[t][0]
                if k=='citizen':citizen_c(g,TEAM[t][0],c2)
                elif k=='general':general_c(g,c,c2)
                elif k=='van':van_c(g,c,c2)
                elif k=='truck':truck_c(g,c,c2,'truck')
                elif k=='carrier':ship_c(g,*TEAM[t],'carrier')
                elif k=='transport':
                    ship_c(g,c,c2,'boat')
                    for x,y,m in ((-3,-16,c2),(3,-16,wood),(0,16,c2)):g.box(x,y,6,5.4,9,5,m)
                else:model(g,k,t)
    g.make('u',.25);camera(N*cell/2,cell*8,N*cell,cell*16,SC or (2.1 if job=='men' else 1.7),job+'.png',True)
# ---------------------------------------------------------------- buildings
BUILD=['farm','camp','mine','well','rig','univ','library','market','barracks','plant','factory','dock','airbase','silo','fort','granary','mill','smelter','refinery','tower','collider','liberty','space','site']
wheat=mat('d3a53c',.9,vary=.35,scale=1.3);earth=mat('8a6a3c');logm=mat('9a7448',scale=.8)
def derrick(g,z=0):
    for sx in (-1,1):
        for sy in (-1,1):
            for i in range(9):u=6.4*(1-i/10);g.box(sx*u,sy*u,z+1+i*3.6,1.1,1.1,3.8,wood if not z else steel)
    for i in range(8):
        u=6.4*(1-i/10)*2+1;q=z+1+i*3.6;m=wood if not z else gold
        g.box(0,-u/2,q,u,.7,.8,m);g.box(0,u/2,q,u,.7,.8,m);g.box(u/2,0,q,.7,u,.8,m);g.box(-u/2,0,q,.7,u,.8,m)
    g.box(0,0,z+33,5,5,2,steel2);g.cyl(0,0,z+1,.5,32,steel,n=8)
def build(g,k,t,px,py):
    c,c2=TEAM[t]
    def go(dx,dy,yw=0,s=1,z=0):at(g,px+dx,py+dy,yw,s,z)
    go(0,0,-32)
    if k=='farm':
        go(0,2,45);g.box(0,0,.1,40,40,.5,earth)
        for i in range(13):
            for j in range(9):g.box(-18+i*3,-17.8+j*4.45,.4,2.1,4.2,3+random.random()*1.8,wheat,.75)
        go(0,-15,45,.62);house(g,15,12,8,1);flagpole(g,10,-6,0,t,20)
    if k=='camp':
        g.box(0,2,0,24,15,9,wood);g.gable(0,2,9,24,15,7,c,wood)
        for j in range(3):
            for i in range(5-j):g.cyl(-20,-14+i*3.6+j*1.8,1.8+j*3.1,1.8,22,logm,axis='x',n=10)
        g.box(12,-14,0,8,8,3,wood);g.cyl(12,-14,3,2.6,5,logm,n=10)
    if k=='mine':
        g.box(0,2,0,18,16,14,wood);g.gable(0,2,14,18,16,7,c,wood);g.box(0,-6.2,0,9,.8,10,dark)
        for i in range(3):g.box(-13+i*9,-15-i*2,1.4,7,5,3.4,steel2);g.box(-13+i*9,-15-i*2,4.6,6,4,1.6,gold)
        g.box(0,-17,0,40,1,.8,steel);g.box(0,-13,0,40,1,.8,steel);g.cyl(12,6,0,3,22,steel2,2,10)
    if k=='well':g.box(0,0,0,20,20,1,mat('6e5a3c'));derrick(g);go(17,3);g.cyl(0,0,0,5,8,white,n=18);g.cyl(0,0,4,5.2,2,c,n=18);go(-15,5,-32);g.box(0,0,0,10,9,7,brick);g.box(0,0,7,11,10,1,c)
    if k=='rig':
        for sx in (-14,14):
            for sy in (-12,12):g.cyl(sx,sy,-6,2.4,20,gold,n=12)
        g.box(0,0,13,38,34,4,steel2);derrick(g,17);g.box(12,-9,17,12,12,9,white);g.box(12,-9,26,13,13,1,c);g.cyl(-13,-10,17,5.5,1,c,n=20)
    if k=='univ':
        g.box(0,0,0,44,34,1.6,stone2);g.box(0,4,1.6,36,18,13,brick);windows(g,0,4,2,36,18,12,win,4,6);g.gable(0,4,14.6,36,18,9,slate,brick)
        for x in (-15,15):g.box(x,-6,1.6,9,12,17,brick);windows(g,x,-6,3,9,12,14,win);g.box(x,-6,18.6,10,13,8,c,.05)
        g.box(0,-5,1.6,9,8,26,stone);g.box(0,-5,27.6,10,9,10,c2,.05);g.box(0,-9.4,18,4,.5,4,white)
    if k=='library':
        g.box(0,0,0,44,36,2,stone2);g.box(0,0,2,40,32,1.6,pale);g.box(0,3,3.6,32,20,14,white);windows(g,0,3,4,32,20,13,win,4.2,6,2,3.8)
        for i in range(8):g.cyl(-14+i*4,-9.5,3.6,1.2,13,white,1,12)
        g.box(0,-8,16.6,34,9,2,pale);g.gable(0,1,18.6,34,24,8,c,white);g.cyl(0,2,24,6,7,white,n=24);g.dome(0,2,31,6.6,gold,1)
    if k=='market':
        g.box(0,0,0,46,38,1,stone2)
        for i,(x,y) in enumerate(((-14,-9),(0,-11),(14,-9),(-14,9),(14,9))):
            for a in (-4,4):
                for b in (-4,4):g.box(x+a,y+b,1,.8,.8,8,wood)
            g.box(x,y,9,11,11,5,[c,white,gold,green,c][i],.12);g.box(x,y,1,8,7,3,wood);g.box(x,y,4,7,6,1.6,[gold,brick,green,brick,gold][i])
        g.box(0,6,1,14,12,13,stone);windows(g,0,6,1,14,12,12,win);g.gable(0,6,14,14,12,7,tile,stone)
    if k=='barracks':
        g.box(0,0,0,48,40,1,earth);g.box(0,9,1,42,14,12,stone);windows(g,0,9,1,42,14,11,win,4,6);g.gable(0,9,13,42,14,7,c,stone);g.box(-15,-8,1,12,16,10,stone);g.gable(-15,-8,11,12,16,6,c,stone)
        for i in range(4):g.box(2+i*5.5,-9,1,.8,.8,9,wood);g.box(2+i*5.5,-9,6,4,.8,1,wood)
        flagpole(g,18,-14,1,t,26)
    if k=='plant':
        g.box(0,0,0,50,40,1,conc2);g.box(0,4,1,42,24,13,steel);windows(g,0,4,1,42,24,12,win,5,7,2.6,3)
        for i in range(4):g.box(-15+i*10,4,14,9,24,4,c,.7,1)
        for x in (-10,6):g.box(x,-8.2,1,11,.8,10,dark)
        for i in range(3):g.cyl(20,-12+i*5,0,1.9,4,dark,n=12)
    if k=='factory':
        works(g);go(21,6,-32,.8);works(g);go(-2,17,-32);g.box(0,0,0,26,8,1,conc2);g.box(-6,0,1,8,6,5,c);g.box(5,0,1,8,6,4,gold)
    if k=='dock':
        go(0,0,-32);
        for y in (-13,13):g.box(0,y,1,60,8,2.4,wood);[g.box(x,y+s*3.6,-5,1.8,1.8,8,dark) for x in range(-28,29,8) for s in (-1,1)]
        g.box(-24,0,1,12,34,2.4,wood);g.box(-24,0,3.4,11,18,9,brick);g.gable(-24,0,12.4,11,18,6,c,brick)
        for sx in (-3,3):
            for sy in (-3,3):g.box(4+sx,13+sy,3,1.1,1.1,18,gold)
        g.box(10,13,21,28,2.4,2.2,gold);g.box(3,13,21,7,6,5,c)
    if k=='airbase':
        go(0,0,-32);g.box(6,-7,.1,18,78,.6,asphalt)
        for i in range(8):g.box(6,-40+i*9.4,.75,.9,5,.1,white)
        for y in (8,-10):g.box(-20,y,0,16,15,5,conc);g.cyl(-28,y,5,7.6,16,c,axis='x',n=22);g.box(-11.8,y,0,.6,11,10,dark)
        g.box(-20,24,0,7,7,15,conc);g.box(-20,24,15,10,10,5,glassb,1.15);g.box(-20,24,20,12,12,1,c)
    if k=='silo':
        g.box(0,0,0,48,40,2,conc2)
        for x,y in ((-12,-8),(4,-8),(-12,9)):g.cyl(x,y,2,6.4,2.4,conc,n=26);g.cyl(x,y,4.4,5,.3,dark,n=26);g.cyl(x,y,1,2.3,9,white,n=16);g.cyl(x,y,10,2.3,6,TEAM[1][0],.1,16)
        g.box(15,8,2,12,16,9,conc);windows(g,15,8,2,12,16,8,win);g.box(15,8,11,13,17,1,c);g.cyl(15,8,12,.5,12,steel,n=8);g.dome(16,-10,2,6,white,1)
    if k=='fort':
        g.box(0,0,0,40,40,4,stone2,.95);g.box(0,0,4,34,34,12,stone,.93);g.box(0,0,16,33,33,1.6,pale)
        for sx in (-15,15):
            for sy in (-15,15):
                g.cyl(sx,sy,0,6.6,21,stone,6,18);g.cyl(sx,sy,21,7,2,pale,n=18);[g.box(sx+6*math.cos(a),sy+6*math.sin(a),23,2,2,2,pale) for a in np.arange(0,6.28,1.05)];g.cyl(sx,sy,23,.8,1,c)
        g.box(0,0,17,16,16,10,stone);g.dome(0,0,27,8,c,.8);g.cyl(0,-4,29,1.4,16,steel2,1.1,12,'y') if 0 else None;g.box(0,-18,2,8,2,10,wood);flagpole(g,0,0,33,t,16)
    if k=='granary':
        for x,y in ((-8,6),(6,6),(-1,-7)):g.cyl(x,y,0,6,20,white,n=20);g.dome(x,y,20,6,c,.8,20)
        g.box(16,-2,0,10,14,8,brick);g.gable(16,-2,8,10,14,5,tile,brick)
    if k=='mill':
        g.box(0,4,0,28,16,11,wood);g.gable(0,4,11,28,16,8,c,wood);g.cyl(16,4,8,8,2,steel,axis='x',n=24)
        for i in range(5):g.box(-10+i*5,-12,0,4,14,1.2+i%3,logm)
    if k=='smelter':
        works(g);go(-2,14,-32);g.cyl(0,0,0,6,20,brick2,3.6,18);g.cyl(0,0,20,3.8,1,mat('ff8a2e',vary=0,glow=4),n=16);g.box(12,0,0,8,7,4,c)
    if k=='refinery':
        for x,y,r,h in ((-14,8,7,9),(-14,-8,7,9),(3,11,3,30),(11,11,2.4,24),(3,-2,2.6,20)):g.cyl(x,y,0,r,h,white if r>4 else steel,n=20);g.cyl(x,y,h*.6,r*1.05,2,c,n=20)
        for z in (6,12):g.box(4,4,z,18,1,1,steel2);g.box(4,4,z,1,18,1,steel2)
        g.box(14,-8,0,12,10,8,brick);g.cyl(18,8,0,.8,34,steel,n=8);g.dome(18,8,34,1.8,mat('ff8a2e',vary=0,glow=4),1.6,10,4)
    if k=='tower':   # iron lattice tower
        im=mat('7a5a3f',.5,.4,.1);n=16
        for i in range(n):
            z=i*4.6;u=17*(1-i/n)**1.75+1.2;u2=17*(1-(i+1)/n)**1.75+1.2
            for sx in (-1,1):
                for sy in (-1,1):g.box(sx*(u+u2)/2,sy*(u+u2)/2,z,max(1.4,4.2-i*.22),max(1.4,4.2-i*.22),4.8,im)
            if i in(4,9) or i>9:g.box(0,0,z,2*u+4,2*u+4,1.6,im)
        g.cyl(0,0,73,.6,12,im,.2,8);g.box(0,0,0,44,44,.6,pale)
    if k=='collider':
        for i in range(36):
            a=i*math.pi/18;go(24*math.cos(a),13.8*math.sin(a),0,1);g.cyl(0,0,0,3.4,5.4,steel if i%3 else c,n=12);g.dome(0,0,5.4,3.4,white,.5,12,3)
        go(0,-2,-32);g.box(0,0,0,20,16,10,glassb);g.box(0,0,10,21,17,1.4,white);g.dome(0,0,11,6,c,.8)
    if k=='liberty':
        v=mat('7fb09a',.6,.2,.1);g.box(0,0,0,34,34,4,stone);g.box(0,0,4,22,22,7,stone,.9);g.box(0,0,11,13,13,15,pale,.85);g.cyl(0,0,26,5,24,v,3.2,14);g.dome(0,0,50,3.4,v,.8);g.cyl(0,0,51,1.8,3,v,n=12);g.dome(0,0,54,2.4,v,1.2)
        for i in range(7):a=i*math.pi/6;g.box(3.6*math.cos(a),0,57+2.6*math.sin(a),1,.6,1.6,v)
        g.cyl(3.6,0,48,1.2,16,v,1,10);g.cyl(3.6,0,64,1.8,1.4,gold,n=12);g.dome(3.6,0,65.4,1.6,gold,1.8,12,4);g.box(-4,-2.6,44,3.4,1.4,6,v)
    if k=='space':
        g.box(0,0,0,42,42,2,conc2);g.cyl(0,0,2,4,48,white,n=22);g.cyl(0,0,50,4,9,white,.4,22);g.cyl(0,0,22,4.1,5,c,n=22)
        for a in (-1,1):g.cyl(a*6.2,0,2,2.2,30,white,n=16);g.cyl(a*6.2,0,32,2.2,5,c,.2,16)
        for i in range(12):
            for sx in (-2.6,2.6):g.box(14+sx,4,2+i*4.6,1,1,4.8,gold)
            g.box(14,4,2+i*4.6,6,1,.9,gold)
        g.box(9,3,40,10,2,1.6,gold);g.box(-16,12,2,10,12,8,white)
    if k=='site':
        g.box(0,0,0,38,32,.6,earth)
        for x in (-14,0,14):
            for y in (-11,11):g.box(x,y,0,1.2,1.2,17,wood)
        for z in (7,15):g.box(0,-11,z,30,.9,1,wood);g.box(0,11,z,30,.9,1,wood);g.box(-14,0,z,.9,22,1,wood);g.box(14,0,z,.9,22,1,wood)
        g.box(-5,0,.6,12,9,4,brick);g.box(9,-3,.6,7,10,2.6,logm);g.box(5,8,.6,6,5,3,stone)
if job=='build':
    catcher();g=Mesh();cw,ch=112,112
    for i,k in enumerate(BUILD):
        for t in (0,1):build(g,k,t,(i%12)*cw+cw/2,(i//12*2+t)*ch+74)
    g.make('b',.2);camera(6*cw,2*ch,12*cw,4*ch,SC or 2,'build.png',True)
# ---------------------------------------------------------------- land
if job=='land':
    K=SC or 1.8;q=2;w,h=int(WW*q),int(WH*q);X,Y=np.meshgrid(np.arange(w)/q,np.arange(h)/q);X=X.astype('f4');Y=Y.astype('f4')
    def noise(n,seed,sy=SY):
        r=np.random.default_rng(seed);gw=int(WW/n)+4;gh=int(WH*sy/n)+4;G=r.random((gh,gw)).astype('f4');u=X/n;v=Y*sy/n;a=u.astype(int);b=v.astype(int);f=u-a;p=v-b;f=f*f*(3-2*f);p=p*p*(3-2*p)
        return (G[b,a]*(1-f)+G[b,a+1]*f)*(1-p)+(G[b+1,a]*(1-f)+G[b+1,a+1]*f)*p
    def fbm(n,seed,o=4):
        t=0;z=0;k=1
        for i in range(o):t=t+noise(n/2**i,seed+i*31)*k;z+=k;k*=.55
        return t/z
    st=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    col=lambda c:np.array([int(c[i:i+2],16) for i in (0,2,4)],'f4')
    A=np.empty((h,w,3),'f4');A[:]=col('878c46')
    def lay(c,m):m=np.clip(m,0,1)[...,None];A[:]=A*(1-m)+col(c)*m
    m1,m2,m3,fine,grit=fbm(150,1),fbm(70,2),fbm(38,3),noise(3.2,4),noise(1.6,5)
    lay('68783a',st(.50,.66,m1));lay('a79a52',st(.50,.68,m2));lay('bf9f5e',st(.60,.76,m3)*.7);lay('7a8a3c',st(.54,.7,fbm(50,8))*.6);lay('9d7a47',st(.68,.82,fbm(44,9))*.6)
    for p in WOODS:lay('5c6331',1-st(.8,1.25,ell(X,Y,p)+(m3-.5)*.5))
    for p in HILLS:lay('8d7a58',1-st(.8,1.4,ell(X,Y,p)+(m3-.5)*.6))
    for a,b in OILS:lay('3a3226',(1-st(.55,1,ell(X,Y,(a,b,19,12))+(m3-.5)*.7))*.85)
    for a,b in RARE:lay('d9c27a',(1-st(.6,1,ell(X,Y,(a,b,24,15))+(m3-.5)*.5))*.6)
    cs=coast(Y).astype('f4');rv=np.abs(Y-river(X))-rwidth(X)+(noise(14,31)-.5)*5;rv=np.where(X<cs+30,rv,99).astype('f4')
    lay('7e8a40',1-st(6,18,rv));lay('c3a86a',1-st(1,7,rv));lay('6fa39a',1-st(-2,1.2,rv));lay('3f8791',1-st(-9,-2,rv));lay('2c6b80',1-st(-22,-8,rv))
    sea=X-cs-(noise(26,41)-.5)*9;wat=st(0,1.5,sea);isl=np.full_like(X,199)
    for a,b,rw,rh in [ISLE]+ISLETS:isl=np.minimum(isl,(ell(X,Y,(a,b,rw+3,rh+3))-1)*min(rw,rh)+(noise(17,51)-.5)*7)
    shore=np.where(sea>0,np.minimum(sea,isl),sea)
    lay('c9b077',st(-9,-1,sea)*(sea<40)*st(1,4,rv+(sea>0)*9));G0=A.copy()
    mouth=st(1,6,rv+(sea>9)*9);lay('8fc3b4',st(-.5,1.5,sea)*mouth);lay('4fa3a6',st(3,14,shore)*(sea>0));lay('2f7f98',st(12,34,shore)*(sea>0));lay('21648a',st(30,75,shore)*(sea>0));lay('1b5478',st(80,190,shore+m1*60)*(sea>0))
    foam=(1-st(0,1.3,np.abs(shore-3.4-2*np.sin(m2*40))))*(sea>0)*st(3,9,rv)*st(.4,.6,noise(8,61));lay('e6f1e4',foam*.8)
    on=(sea>0);lay('d6bd84',(1-st(-1,1,isl))*on);lay('8d9447',(1-st(-9,-4,isl))*on);lay('6d8038',(1-st(-14,-8,isl))*on*st(.45,.6,m2))
    for a,b in RIGS:lay('122f3d',(1-st(.5,1,ell(X,Y,(a,b,22,14))+(m3-.5)*.7))*.75)
    for a,b in OILS[-1:]:lay('3a3226',(1-st(.55,1,ell(X,Y,(a,b,19,12))+(m3-.5)*.7))*.85)
    for p in [HILLS[-1]]:lay('8d7a58',1-st(.8,1.4,ell(X,Y,p)+(m3-.5)*.6))
    water=np.maximum(st(-1,1,-rv),wat*st(0,1,isl));rip=noise(5,71)*.6+noise(2.3,72)*.4;A[:]*=1+((rip-.5)*.16*water)[...,None]
    lay('d9efe8',water*st(.80,.9,noise(7,73)*.6+noise(3,74)*.4)*.22)
    H=fbm(90,81,5);ax=np.gradient(H,axis=1)*q*9;ay=np.gradient(H,axis=0)*q*9
    A[:]*=1+(np.clip(-ax*1.2+ay*.6,-.12,.12)*(1-water))[...,None];A[:]*=1+(((fine-.5)*.13+(grit-.5)*.17)*(1-water))[...,None]
    img=bpy.data.images.new('paint',w,h);px=np.ones((h,w,4),'f4');px[...,:3]=np.clip(A,0,255)[::-1]/255;img.pixels.foreach_set(px.ravel());img.pack()
    nx,ny=700,800;gx=np.linspace(-60,WW+60,nx);gy=np.linspace(-60,WH+200,ny);GX,GY=np.meshgrid(gx,gy)
    def ridged(x,y,seed=5):
        r=np.random.default_rng(seed);t=np.zeros_like(x)
        for i in range(5):f=.022*2**i;p=r.random(4)*6.28;t+=(1-np.abs(np.sin(x*f+p[0]+1.3*np.sin(y*SY*f*.7+p[1]))*np.cos(y*SY*f+p[2]+1.1*np.sin(x*f*.8+p[3]))))**2*.5**i
        return t/1.9
    def height(x,y):
        x=np.asarray(x,float);y=np.asarray(y,float);z=np.zeros_like(x)
        for p in HILLS:e=np.clip(1.05-ell(x,y,p),0,1);z=np.maximum(z,np.clip(e*2.4,0,1)*min(1,p[2]/50)*(12+46*ridged(x,y)**1.4))
        return z
    GZ=height(GX,GY);V=np.stack([GX,-GY*SY,GZ],-1).reshape(-1,3);I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[1:,:-1],I[1:,1:],I[:-1,1:],I[:-1,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('ground');me.from_pydata(V.tolist(),[],F.tolist());uv=me.uv_layers.new();li=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li);U=np.stack([GX/WW,1-GY/WH],-1).reshape(-1,2)[li];uv.data.foreach_set('uv',U.astype('f4').ravel());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'render.py')).read()
    # Ground shader and tree shapes are taken straight from the first map.
    a=src.index("    gm=bpy.data.materials.new('ground')");b=src.index("    def clear(x,y,r=0):");import textwrap;exec(textwrap.dedent(src[a:b]).replace("me.materials.append(gm)","me.materials.append(gm)"),globals())
    mr.inputs['From Min'].default_value=6;mr.inputs['From Max'].default_value=24
    def tree(x,y,k,i):
        o=bpy.data.objects.new('t',kinds[i]);o.location=(x,-y*SY,float(height(x,y)));o.scale=(k,k,k*random.uniform(.9,1.15));o.rotation_euler=(0,0,random.random()*6.28);S.collection.objects.link(o)
    cnt=0
    for i,p in enumerate(WOODS):
        for _ in range(int(p[2]*p[3]*.115)):
            a=random.random()*6.28;d=math.sqrt(random.random())*random.uniform(.93,1.04)*(1+.09*math.sin(3*a+i*2)+.07*math.sin(5*a+i));tree(p[0]+p[2]*d*math.cos(a),p[1]+p[3]*d*math.sin(a),random.uniform(.68,1),random.randrange(5,7) if (i%8) in(2,5) else random.randrange(5));cnt+=1
    for p in ISLETS:
        for _ in range(int(p[2]*p[3]/36)):t=random.random()*6.28;d=math.sqrt(random.random())*.66;tree(p[0]+p[2]*d*math.cos(t),p[1]+p[3]*d*math.sin(t),random.uniform(.6,.9),random.randrange(5))
    for _ in range(420):
        x,y=random.uniform(4,1000),random.uniform(6,1594)
        if x<float(coast(y))-12 and abs(y-800)>46 and all(abs(x-a)>34 or abs(y-b)>26 for a,b in OILS+RARE) and (abs(x-470)>150 or abs(abs(y-800)-530)>90):tree(x,y,random.uniform(.42,.72),random.randrange(7));cnt+=1
    print('trees',cnt);rock=mat('8b8069',.95,vary=.4,scale=.3);g=Mesh()
    for p in HILLS:
        for i in range(9):a=random.random()*6.28;at(g,p[0]+p[2]*1.02*math.cos(a),p[1]+p[3]*1.02*math.sin(a));blob(g,0,0,1,random.uniform(2.5,5),rock,.8,i)
    for b in BR:
        at(g,b,800);ln=92*SY;s0=1.5;g.box(0,0,.6,31*s0,ln,1.6,conc);g.box(0,0,2.2,25*s0,ln,.35,mat('a59a82',vary=.25,scale=.8))
        for s in (-1,1):
            g.box(s*14.6*s0,0,2,2.4,ln,4,stone)
            for i in range(9):g.box(s*14.6*s0,-ln/2+i*ln/8,0,4.4,5,9 if i%2==0 else 7,pale)
    g.make('things',.18)
    # Two overlapping halves, each best run on its own (add 0 or 1 as a fifth argument) to stay within memory. They join once both exist.
    for i in ([int(sys.argv[5])] if len(sys.argv)>5 else (0,1)):camera(WW/2,WH*(.25+.5*i)+(20 if i==0 else -20),WW,WH/2+40,K,'half%d.png'%i)
    from PIL import Image
    if not all(os.path.exists(out+'/half%d.png'%i) for i in (0,1)):sys.exit()
    a,b=[Image.open(out+'/half%d.png'%i).convert('RGB') for i in (0,1)];h=round(WH*K/2);c=Image.new('RGB',(a.width,h*2));c.paste(a.crop((0,0,a.width,h)),(0,0));c.paste(b.crop((0,b.height-h,b.width,b.height)),(0,h));c.save(out+'/land.png')
