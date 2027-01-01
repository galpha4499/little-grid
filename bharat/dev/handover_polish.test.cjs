const fs=require('fs'),assert=require('node:assert/strict');const h=fs.readFileSync('bharat/index.html','utf8');
assert(h.includes('Akhand Bharat · <span id=offline>'));assert(!h.includes('The Singularity: Earth · '));assert(h.includes('Offline cache not ready. Keep this page open or reload online.'));
const code=h.slice(h.indexOf('function fitGalleryPortrait('),h.indexOf('function paint(el)'));
const fn=new Function('const min=Math.min;'+code+';return fitGalleryPortrait')();
const n=96,w=n*3,p=new Uint8ClampedArray(w*w*4);for(let y=75;y<210;y++)for(let x=40;x<247;x++)p[(y*w+x)*4+3]=255;
let a;fn({drawImage:(...args)=>a=args},{canvas:{width:w,height:w},getImageData:()=>({data:p})},n);
assert.deepEqual(a.slice(1,5),[40,75,207,135]);assert(a[7]<=n-8&&a[8]<=n-8);assert(a[5]>=4&&a[6]>=4);
assert(h.includes('dialog.wood{background:var(--glass)'));
console.log('Branding, dialog palette, offline fallback and oversized portrait fit pass.');
