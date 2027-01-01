// Both scripts of a page share one scope, so a name used twice stops the game. node syntax.cjs <page.html>
const h=require('fs').readFileSync(process.argv[2],'utf8'),L=[...h.matchAll(/<script(?: id=engine)?>([\s\S]*?)<\/script>/g)].map(m=>m[1].replace("'use strict'",''))
new (require('vm').Script)(L.join('\n;\n'));console.log('syntax ok',L.length,'scripts')
