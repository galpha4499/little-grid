"""Bake the two player rows offline. Run directly to refresh the lossless art."""
from pathlib import Path
from base64 import b64encode

HERE=Path(__file__).resolve().parent
SHEET=HERE/'expedition_paint.webp'
MARK='BHARAT_EXPEDITION_VEHICLE_MATERIALS_V2'


def bake():
    import subprocess
    from PIL import Image
    motor=Image.open(HERE.parent/'base/motor.webp').convert('RGBA')
    assert motor.size==(2048,3072)
    cells=[motor.crop((x,y,x+128,y+128)) for y in (128,896) for x in range(0,2048,128)]
    painted=subprocess.run(['node',str(HERE/'expedition_paint.cjs')],
        input=b''.join(c.tobytes() for c in cells),capture_output=True,check=True).stdout
    atlas=Image.new('RGBA',(2048,256))
    size=128*128*4
    for n,c in enumerate(cells):
        cell=Image.frombytes('RGBA',c.size,painted[n*size:(n+1)*size])
        assert cell.getchannel('A').tobytes()==c.getchannel('A').tobytes()
        assert cell.tobytes()!=c.tobytes()
        atlas.paste(cell,(128*(n%16),128*(n//16)))
    atlas.save(SHEET,lossless=True,method=4,exact=True)
    assert Image.open(SHEET).convert('RGBA').tobytes()==atlas.tobytes()


def apply_expedition_vehicle_materials(html):
    if MARK in html:return html
    assert "MOTOR=['atgm','scout','tank','heavy','gun','mlrs','sam','truck'" in html
    assert SHEET.stat().st_size<=240000
    src="""// BHARAT_EXPEDITION_VEHICLE_MATERIALS_V2
// Two offline-painted rows, 2 MiB decoded. Fall back to the original while loading.
let expeditionPaint=null;
artReady.then(async()=>{
 try{
  const sheet=new Image();
  sheet.src='data:image/webp;base64,PAINT_DATA';
  await sheet.decode();
  if(sheet.naturalWidth===2048&&sheet.naturalHeight===256)expeditionPaint=sheet
 }catch{}
},()=>{});
function expeditionMotorPicture(k,side){
 return side===0&&S?.sc&&!S.test&&!S.prac&&(k==='scout'||k==='truck')?expeditionPaint:null
}
""".replace('PAINT_DATA',b64encode(SHEET.read_bytes()).decode())
    anchor='function sprite(k,s,h,a,b,g=x,bearing=h*2,v=1){'
    assert html.count(anchor)==1
    html=html.replace(anchor,src+anchor)
    a='if(i>=0)g.drawImage(ART.motor,bearing*128,(s*12+i)*128,128,128,a-32*v,b-36*v,64*v,64*v)'
    b='if(i>=0){const art=expeditionMotorPicture(k,s);g.drawImage(art||ART.motor,bearing*128,art?(k===\'truck\'?128:0):(s*12+i)*128,128,128,a-32*v,b-36*v,64*v,64*v)}'
    assert html.count(a)==1
    return html.replace(a,b)

if __name__=='__main__':
    bake()
