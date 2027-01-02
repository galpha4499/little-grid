"""Original modern support crew material refinement, offline only.

Usage: python3 bharat/dev/modern_engineer_materials.py ORIGINAL_BHARAT TARGET_BHARAT
No renderer code or geometry, no new assets/cache paths. Source hashes prevent
iterated re-encoding. Authored changes confined to left-team opaque blue workwear;
right half unchanged before the final quality-90 WebP compression.
"""
from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
import hashlib, sys
SOURCE={
 'base/artisan.webp':'a3662904d7ed1dc25cfcf3687664e4c2fd691fb158001c381a7feabcd1c1738f',
 'people1.webp':'a6bad81a01ed85e13bbb58c20ff01ec48cd664eb1da215574b108bbbb037f952',
 'people2.webp':'89e9684a87ddafca436832c75834f3ebf9307997353ef92681307ea2047f748d',
 'people3.webp':'01db14ffc1fcd61ae641cf774ccb3fe2c35681fa17a52a2ac1ea261b9f1c2236',
 'people4.webp':'157fadfc6bde91fe458bcfea269926147199b29ab0384000545e98f1e6a5fc74',
 'people5.webp':'669e3d06d4f78513d760f1c5ac8e2cfc39917bb1e25cada19764568bc9b448e5',
}

def refine(img):
    a=np.array(img.convert('RGBA')); w=a.shape[1]//2
    left=a[:,:w,:3].astype(np.float32); r,g,b=left.transpose(2,0,1); alpha=a[:,:w,3]
    # Opaque original blue textiles and hard hats; skin, tan utility straps and
    # steel tools remain untouched. Antialiased edges and cast shadows stay.
    blue=b-r-2*np.maximum(0,r-g)
    mask=(alpha>=180)&(blue>13)&(g-r>=5)&(b>65)
    strength=np.clip((blue-13)/25,0,1)*np.clip((alpha-180)/65,0,1)
    # Blue remains expedition identity. Matte steel cloth/vest contrasts against
    # khaki utility straps; brighter safety hard hats retain blue visibility.
    bright=np.clip((b-155)/65,0,1)*np.clip((g-95)/65,0,1)
    lum=.2126*r+.7152*g+.0722*b
    smooth=np.asarray(Image.fromarray(np.uint8(lum)).filter(ImageFilter.GaussianBlur(.65)),dtype=np.float32)
    detail=np.clip((lum-smooth)*.35,-8,8)
    target=np.stack([r+22+18*bright+detail,g+16+7*bright+detail,b-10-25*bright+detail],axis=2)
    weight=mask*strength
    a[:,:w,:3]=np.uint8(np.clip(np.round(left+(target-left)*weight[...,None]),0,255))
    return Image.fromarray(a,'RGBA')

def main(src,dst):
    if src.resolve()==dst.resolve(): raise ValueError('Keep an intact source directory')
    for name,digest in SOURCE.items():
        p=src/name; q=dst/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest, f'Original sprite changed: {name}'
        a=Image.open(p).convert('RGBA'); b=refine(a)
        aa=np.asarray(a); bb=np.asarray(b); w=a.width//2
        assert np.array_equal(aa[:,:,3],bb[:,:,3]); assert np.array_equal(aa[:,w:],bb[:,w:])
        q.parent.mkdir(parents=True,exist_ok=True); b.save(q,quality=90,method=4,exact=True)
        yy=np.asarray(Image.open(q).convert('RGBA'));assert np.array_equal(yy[:,:,3],aa[:,:,3])
        print(name,p.stat().st_size,q.stat().st_size,hashlib.sha256(q.read_bytes()).hexdigest())

if __name__=='__main__': main(Path(sys.argv[1]),Path(sys.argv[2]))
