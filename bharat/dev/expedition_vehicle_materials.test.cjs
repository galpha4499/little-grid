const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const a=html.indexOf('// BHARAT_EXPEDITION_VEHICLE_MATERIALS_V2'),b=html.indexOf('function sprite(',a);
assert(a>=0&&b>a);
const code=html.slice(a,b),paint=fs.readFileSync(path.join(__dirname,'expedition_paint.webp'));
assert(paint.length<=240000&&code.includes('data:image/webp;base64,'+paint.toString('base64')));
assert(!/getImageData|putImageData|createElement/.test(code));
assert(html.includes("g.drawImage(art||ART.motor,bearing*128,art?(k==='truck'?128:0):(s*12+i)*128,128,128,a-32*v,b-36*v,64*v,64*v)"));
const world={sc:{},test:false,prac:false},sheet={};
const picture=new Function('S','expeditionPaint',code.slice(code.indexOf('function expeditionMotorPicture'))+';return expeditionMotorPicture')(world,sheet);
assert.equal(picture('scout',0),sheet);assert.equal(picture('truck',0),sheet);
for(const k of ['heli','atgm','general','van','merchant'])assert.equal(picture(k,0),null);
assert.equal(picture('truck',1),null);
world.prac=true;assert.equal(picture('truck',0),null);world.prac=false;
world.test=true;assert.equal(picture('scout',0),null);world.test=false;
world.sc=null;assert.equal(picture('scout',0),null);
const api={shadeExpeditionMotor:require('./expedition_paint.cjs')};
const raw=new Uint8ClampedArray(128*128*4),put=(x,y,c)=>raw.set(c,(y*128+x)*4),at=(x,y,q)=>Array.from(q.slice((y*128+x)*4,(y*128+x+1)*4));
for(let y=40;y<80;y++)for(let x=40;x<80;x++)put(x,y,[90,110,140,255]);
for(const [x,y,c] of [[55,55,[40,85,170,255]],[56,55,[170,150,110,255]],[57,55,[45,50,54,255]],[58,55,[220,100,50,255]],[59,55,[20,26,30,120]],[60,55,[80,100,130,224]]])put(x,y,c);
const pixels=new Uint8ClampedArray(raw);api.shadeExpeditionMotor(pixels,'truck');
for(let i=0;i<raw.length;i+=4){assert.equal(raw[i+3],pixels[i+3]);if(raw[i+3]<240)assert.deepEqual(pixels.slice(i,i+4),raw.slice(i,i+4))}
assert(at(55,55,pixels)[2]-at(55,55,pixels)[0]>at(55,55,raw)[2]-at(55,55,raw)[0]);assert(at(56,55,pixels)[0]-at(56,55,pixels)[2]>at(56,55,raw)[0]-at(56,55,raw)[2]);assert(at(57,55,pixels)[0]<at(57,55,raw)[0]);assert.deepEqual(at(58,55,pixels),at(58,55,raw));

console.log('Offline scout and truck materials, alpha, lamps, campaign scope, atlas size and exact rectangles PASS');
