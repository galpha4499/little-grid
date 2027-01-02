"""Offline material pass for the inherited CC BY-SA historical foot archer atlases.

Usage: python3 bharat/dev/archer_materials.py <pristine-bharat-dir> <candidate-bharat-dir>
Preserve exact atlas alpha, cell dimensions and anchors. No new runtime image.
"""
from pathlib import Path
import argparse,json,hashlib
import numpy as np
from PIL import Image,ImageFilter

KEYS=('sarcher','uarcher')
def mask(px,axis_min,axis_max,edge=2):
    return np.clip((px-axis_min)/edge,0,1)*np.clip((axis_max-px)/edge,0,1)

def repaint(src,metadata,kind):
    old=np.asarray(src.convert('RGBA'),dtype=np.uint8)
    out=old.copy()
    standing=(metadata['rows']['fall'][0])*metadata['bearings']
    for idx,z in enumerate(metadata['cells']):
        x,y,w,h,ox,oy=z
        c=old[y:y+h,x:x+w];rgb=c[:,:,:3].astype(np.float32);alpha=c[:,:,3]
        R,G,B=rgb.transpose(2,0,1);lum=.2126*R+.7152*G+.0722*B
        yy,xx=np.indices(alpha.shape,dtype=np.float32);yr=yy-oy
        # Each packed frame is independently bounded; falling poses preserve
        # their existing palette and use only gentle main-cloth contrast.
        upright=idx<standing
        active=np.clip((alpha.astype(float)-130)/110,0,1)
        if upright:
            torso=(alpha>185)&(yr<-17)&(yr>-35)
            mid=float(np.median(xx[torso])) if torso.any() else ox
            body=mask(xx,mid-9,mid+9,2.5)*mask(yr,-39,-7,3)
        else:
            body=np.zeros(alpha.shape)
        # No guessed hue-only skin replacement. Actual existing light fabric
        # is low saturation, compared with the warmer skin/leather values.
        chroma=R-B;neutral=np.clip((30-chroma)/15,0,1)*np.clip((26-(R-G))/15,0,1)
        cloth=active*neutral*np.clip((lum-98)/32,0,1)
        if upright:
            if kind=='sarcher':
                cloth*=mask(yr,-23,-7,2.5)*mask(xx,mid-9,mid+9,2)
            else:
                cloth*=mask(yr,-32,-10,2.5)*mask(xx,mid-9,mid+9,2)
        else:
            cloth*=.65
        # Preserve the inherited tonal modelling. A warmer ivory textile in
        # Sindh, deeper weathered grey linen on the Umayyad archer.
        target=np.stack((lum+(12 if kind=='sarcher' else -3),lum+(7 if kind=='sarcher' else 0),lum+(-2 if kind=='sarcher' else 6)),2)
        target+=(np.clip((lum-128)*.12,-8,12)+(9 if kind=='sarcher' else 4))[:,:,None]
        rgb=rgb+(target-rgb)*cloth[:,:,None]*.9
        # Turban definition only on the original ochre / muted red pixels
        # of the headwrap. A little warm edge and shadow, not a neon marker.
        top=mask(yr,-48,-33,2)*mask(xx,mid-7,mid+7,2) if upright else 0
        if kind=='sarcher':
            head=active*top*np.clip((R-G-10)/22,0,1)*np.clip((G-B-8)/18,0,1)*np.clip((lum-80)/50,0,1)
            delta=np.array([12,7,-3])
        else:
            head=active*top*np.clip((R-G-20)/28,0,1)*np.clip((R-B-12)/25,0,1)
            delta=np.array([10,-3,-2])
        rgb+=head[:,:,None]*delta if upright else 0
        if upright:
            # Refine only existing thin bow pixels outside the core body.
            # Thin vertical support and existing material hue identify the
            # exposed limbs; skin, shadows, bow silhouette remain unchanged.
            solid=(alpha>28).astype(np.uint8)
            vertical=np.zeros_like(solid,dtype=np.int16)
            padded=np.pad(solid,((3,3),(0,0)))
            for k in range(7):vertical+=padded[k:k+h]
            thin=np.clip((5-vertical)/2,0,1)
            outer=np.clip((np.abs(xx-mid)-5.5)/3,0,1)
            bow=mask(yr,-36,-4,3)*outer*thin*np.clip((alpha.astype(float)-22)/65,0,1)
            if kind=='sarcher':
                bow*=np.clip((95-lum)/38,0,1)*np.clip((31-(R-B))/20,0,1)
                # Dark reddish polished timber against green terrain.
                bowdelta=np.array([7,-11,-12])
            else:
                bow*=np.clip((R-G-14)/20,0,1)*np.clip((G-B-7)/16,0,1)
                # Contrast the existing pale wood against the linen.
                bowdelta=np.array([-7,-15,-19])
            rgb+=bow[:,:,None]*bowdelta
            # Existing dark leather seams/quivers only, in the torso zone.
            # Restore richer warm tonal separation, not new props or shapes.
            leather=body*active*np.clip((91-lum)/35,0,1)*np.clip((R-G-7)/18,0,1)*np.clip((G-B-4)/16,0,1)
            rgb+=leather[:,:,None]*np.array([7,1,-5])
        # Gentle edge contrast on near opaque head / garment only; do not
        # sharpen transparent edges, shadows, background or bow silhouettes.
        # A low strength means existing visual scale and fabric grain survive.
        blur=np.asarray(Image.fromarray(np.clip(rgb,0,255).astype('uint8'),'RGB').filter(ImageFilter.GaussianBlur(.65)),dtype=np.float32)
        core=np.clip(cloth+head if upright else cloth,0,1)
        rgb+=(rgb-blur)*core[:,:,None]*.20
        out[y:y+h,x:x+w,:3]=np.clip(np.rint(rgb),0,255).astype(np.uint8)
    assert np.array_equal(old[:,:,3],out[:,:,3])
    return Image.fromarray(out,'RGBA')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
    assert a.source.resolve()!=a.output.resolve(),'Use pristine source, never repaint previous output'
    for n in KEYS:
        sp=a.source/'past'/f'{n}.webp';dp=a.output/'past'/f'{n}.webp'
        meta=json.loads((a.source/'past'/f'{n}.json').read_text())
        assert (a.output/'past'/f'{n}.json').read_bytes()==(a.source/'past'/f'{n}.json').read_bytes()
        old=Image.open(sp);new=repaint(old,meta,n)
        dp.parent.mkdir(parents=True,exist_ok=True)
        new.save(dp,format='WEBP',lossless=True,method=6,exact=True)
        assert np.array_equal(np.asarray(new)[:,:,3],np.asarray(Image.open(dp).convert('RGBA'))[:,:,3])
        print(n,sp.stat().st_size,dp.stat().st_size,hashlib.sha256(dp.read_bytes()).hexdigest())
if __name__=='__main__':main()
