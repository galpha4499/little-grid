from pathlib import Path
P=Path('/tmp/umayyad-round2')
src=(P/'w/tex4.py').read_text()
exec(src.split('guard();mahout();')[0])
body0=body
body=lambda _:body0('m_armor_pants_tunic_long')
umail('uhorse',(112,36,30),(112,36,30),(88,48,40))
umail('ucamel',(112,36,30),(96,80,60),(100,86,68),(.8,.78,.76))
# cloth is brown with subdued red edges. No religious text or insignia.
v,u=np.mgrid[:256,:256];tone=(.81+.35*noise(256,9))*(.92+.15*noise(256,55));dist=np.minimum(np.minimum(u,255-u),np.minimum(v,255-v))
cloth=np.broadcast_to(np.array((81,67,51)),(256,256,3)).copy();cloth=np.where(((dist>=8)&(dist<13))[...,None],np.array((162,58,40)),cloth)
sv(cloth*tone[...,None],'horsecloth.png')
for p,n in [('structural/rome_siege_onager.png','onager.png'),('props/spart_sail_a.png','recurve.png'),('props/quiver_dark.png','quiver.png'),('props/prop_weap.dds','weap.png')]:
 a=np.asarray(Image.open(T+p).convert('RGB')).astype(float);sv(a*np.array((.93,.90,.85)),n)
