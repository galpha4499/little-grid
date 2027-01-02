"""Create a portable single HTML preview; run in repository root, optional output path."""
from pathlib import Path
import base64,json,re,sys
root=Path('bharat');src=(root/'index.html').read_text()
def data(p):return 'data:image/webp;base64,'+base64.b64encode((root/p).read_bytes()).decode()
assets={p.relative_to(root).as_posix():data(p.relative_to(root)) for p in sorted(root.rglob('*.webp')) if 'dev' not in p.relative_to(root).parts}
credits={p.name:p.read_text() for p in sorted((root/'past').glob('*')) if p.suffix.lower() in ('.txt','.md')}
def rep(a,b):
 global src
 assert src.count(a)==1,(a[:120],src.count(a))
 src=src.replace(a,b)
rep('<script id=engine>','<script>const BH_PREVIEW_ASSETS='+json.dumps(assets,separators=(',',':'))+';const BH_PREVIEW_CREDITS='+json.dumps(credits,ensure_ascii=True,separators=(',',':'))+';const bhAsset=p=>BH_PREVIEW_ASSETS[p]||p;</script>\n<script id=engine>')
rep("q.src=[...DEAD,'works','belts','town','walls','works2','carts','rigcopter','space','pastTown','pastTownLife','temple','royalResidence','grandTemple','deviTemple','grandGateway','umayyadCamp','umayyadOutpost','umayyadBurned'].includes(k)?k+'.webp':'base/'+k+'.webp'","q.src=bhAsset([...DEAD,'works','belts','town','walls','works2','carts','rigcopter','space','pastTown','pastTownLife','temple','royalResidence','grandTemple','deviTemple','grandGateway','umayyadCamp','umayyadOutpost','umayyadBurned'].includes(k)?k+'.webp':'base/'+k+'.webp')")
rep("fetch('base/armoured.webp')","fetch(bhAsset('base/armoured.webp'))")
rep("q.src='base/men.webp'","q.src=bhAsset('base/men.webp')")
rep("q.src='people'+i+'.webp'","q.src=bhAsset('people'+i+'.webp')")
rep("q.src='robot'+s+'.webp'","q.src=bhAsset('robot'+s+'.webp')")
rep("q.src='past/'+PAST[k].f+'.webp'","q.src=bhAsset('past/'+PAST[k].f+'.webp')")
if "q.src='past/carriage.webp'" in src:rep("q.src='past/carriage.webp'","q.src=bhAsset('past/carriage.webp')")
if "i.src='past/'+q.file+'.webp'" in src:rep("i.src='past/'+q.file+'.webp'","i.src=bhAsset('past/'+q.file+'.webp')")
if "q.src=DEAD[i]+'.webp'" in src:rep("q.src=DEAD[i]+'.webp'","q.src=bhAsset(DEAD[i]+'.webp')")
for p in ['base/land.webp','base/horizon.webp']:
 src=re.sub(r'url\((["\'])'+re.escape(p)+r'\1\)', 'url("'+assets[p]+'")',src)
src=src.replace('<link rel="apple-touch-icon" href="192.png"><link rel="manifest" href="manifest.json">','')
src=src.replace("HOME_='akhandBharat711'","HOME_='akhandBharat711OfflinePreview'")
src=src.replace('No offline cache here','Standalone · embedded artwork works offline')
Path(sys.argv[1] if len(sys.argv)>1 else 'Akhand-Bharat-Playable-Draft.html').write_text(src)
