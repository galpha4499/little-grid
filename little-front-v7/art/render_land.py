# The Open Front map in calmer greens, with worn boulders. The coast, river, woods, hills and oil stay exactly where render_open.py puts them.
#   python render_land.py land OUTDIR SAMPLES SCALE 0|1      then once more without the last argument to join the halves
import os,re
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/render_open.py').read()
def swap(a,b,n=1):
    global src
    assert src.count(a)>=1,a;src=src.replace(a,b)
swap("col('80a749')","col('74974a')")
swap("lay('43834a',st(.44,.70,m1));lay('b0b355',st(.46,.70,m2));lay('d1ae68',st(.58,.78,m3)*.8);lay('669847',st(.5,.7,fbm(50,8))*.6);lay('a9804c',st(.63,.80,fbm(44,9))*.65)",
 "lay('4d7f45',st(.42,.68,m1));lay('93a352',st(.46,.74,m2)*.7);lay('bda865',st(.57,.78,m3)*.62);lay('5f8c43',st(.5,.7,fbm(50,8))*.6);lay('9a8050',st(.62,.82,fbm(44,9))*.55);lay('a9b45e',st(.55,.8,fbm(24,211,3))*.35);lay('3f7040',st(.58,.82,fbm(17,223,3))*.35)")
swap("lay('d8ca68',st(.61,.79,patch)*st(.40,.64,m2)*.6)","lay('c6bd6a',st(.64,.82,patch)*st(.40,.64,m2)*.38);blade=noise(1.1,301,SY*.62);tuftn=noise(2.6,302,SY*.8);A[:]*=1+((blade-.5)*.20+(tuftn-.5)*.12)[...,None]")
swap("lay('467643',st(.56,.75,patch)*st(.45,.58,m1)*.5)","lay('436f40',st(.56,.75,patch)*st(.45,.58,m1)*.45)")
swap("g.box(0,0,-3,r*1.45,r*1.9,r*1.6+4,rnd.choice(stones),rnd.uniform(.18,.74),.5)","boulder(g,r*1.05,rnd.choice(stones),rnd.uniform(.95,1.5),rnd)")
swap("    g.make('outcrops',.48)","    g.make('outcrops',.3)")
swap("    g=Mesh();stones=[","""    def boulder(g,r,m,tall,q):
        import bmesh
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1);cuts=[]
        for _ in range(11):
            a=q.random()*6.283;b=q.uniform(-.25,1.35);cuts.append((Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))),q.uniform(.60,.88)))
        w=[q.uniform(.85,1.2) for _ in range(2)];P=[]
        for v in bm.verts:
            c=v.co.copy()
            for n_,d in cuts:
                e=c.dot(n_)-d
                if e>0:c-=n_*e
            P.append((c.x*r*w[0],c.y*r*w[1],c.z*r*tall-r*.12))
        g.add(P,[[v.index for v in f.verts] for f in bm.faces],m);bm.free()
    g=Mesh();stones=[""")
swap("('717470','858787','aea999','716859')","('75767a','8b8a86','a39c8c','6c665d')")
swap("os.path.dirname(os.path.abspath(__file__))","here")
exec(compile(src,here+'/render_open.py','exec'))
