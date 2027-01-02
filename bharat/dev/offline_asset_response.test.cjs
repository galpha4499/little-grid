// Exercise the actual service worker install/check handlers in Node using real HTTP Response metadata.
// A 200 HTML fallback for a requested image is not a usable offline image.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const file=process.argv[2]||'bharat/sw.js',src=fs.readFileSync(file,'utf8');
const handlers={},items=new Map(),bad='past/carriage.webp';let networkBad=false,skipped=0;
const key=x=>String(x.url||x).replace(/^https:\/\/test\.local\//,'').replace(/^\.\//,'')||'index.html';
const mime=n=>n.endsWith('.webp')?'image/webp':n.endsWith('.png')?'image/png':n.endsWith('.js')?'text/javascript':n.endsWith('.json')?'application/json':'text/html';
const response=(n,bad=false)=>new Response(bad?'<html>Sign in or asset not found</html>':'stub body for '+n,{status:200,headers:{'content-type':bad?'text/html; charset=utf-8':mime(n)}});
class Request{constructor(url,opts){this.url=url;this.method='GET';this.cache=opts?.cache}}
const cache={async addAll(reqs){for(const r of reqs){let n=key(r);items.set(n,response(n,networkBad&&n===bad))}},async match(r){return items.get(key(r))}};
const caches={async open(){return cache},async keys(){return[]},async delete(){items.clear();return true}};
const self={addEventListener(n,fn){handlers[n]=fn},async skipWaiting(){skipped++},clients:{claim:async()=>{}}};
vm.runInNewContext(src,{Request,Response,caches,self,location:{origin:'https://test.local'},URL});
async function event(n,data={}){let p;handlers[n]({...data,waitUntil(x){p=x}});await p}
async function check(){let answer;await event('message',{data:'check',ports:[{postMessage:x=>answer=x}]});return answer}
(async()=>{
 await event('install');assert.equal(skipped,1);assert.equal(await check(),'earth-ready','Complete valid media cache is ready');
 items.set('base/motor.webp',new Response('binary stub',{status:200,headers:{'content-type':'application/octet-stream'}}));assert.equal(await check(),'earth-ready','Generic binary MIME remains accepted');
 assert(items.has(bad));items.set(bad,response(bad,true));
 assert.equal(await check(),'error','200 HTML fallback at a WebP asset must not report Ready offline');
 networkBad=true;await assert.rejects(event('install'),/offline|asset/i);assert.equal(skipped,1,'Unusable image cache must not activate');
 networkBad=false;await event('install');assert.equal(skipped,2);assert.equal(await check(),'earth-ready','Subsequent valid install succeeds');
 console.log('Actual SW: real HTTP response MIME metadata, fallback rejection on check and install, successful valid recovery PASS');
})().catch(e=>{console.error(e);process.exit(1)});
