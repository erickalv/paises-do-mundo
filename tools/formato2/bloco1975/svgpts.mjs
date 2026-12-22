// contornos de um SVG do Commons em coordenadas da imagem: node svgpts.mjs arquivo.svg saida.json [passo]
import {createRequire} from 'module'; import fs from 'fs'; const {chromium}=createRequire('/opt/node22/lib/node_modules/')('playwright');
const [f,o,p='.6']=process.argv.slice(2); const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1000,height:900}});
await pg.setContent('<body style="margin:0">'+fs.readFileSync(f,'utf8').replace(/^[\s\S]*?(<svg)/,'$1')); if(o.endsWith('.json')) await pg.screenshot({path:o.replace('.json','.png')});
const r=await pg.evaluate(p=>[...document.querySelectorAll('path,polygon,polyline')].map(e=>{const cs=getComputedStyle(e),d=e.tagName=='path'?e.getAttribute('d'):'M'+e.getAttribute('points')+'Z',m=e.getCTM(),subs=[],q=document.createElementNS('http://www.w3.org/2000/svg','path');
 q.setAttribute('d',d);document.querySelector('svg').appendChild(q);const L=q.getTotalLength();let cur=[],lp=null;const n=Math.min(200000,Math.ceil(L/p));
 for(let i=0;i<=n;i++){const a=q.getPointAtLength(Math.min(L,i*L/n)),x=a.x*m.a+a.y*m.c+m.e,y=a.x*m.b+a.y*m.d+m.f;if(lp&&Math.hypot(x-lp[0],y-lp[1])>p*2.5){if(cur.length>3)subs.push(cur);cur=[]}cur.push([+x.toFixed(2),+y.toFixed(2)]);lp=[x,y]}
 if(cur.length>3)subs.push(cur);q.remove();return{id:e.id,fill:cs.fill,stroke:cs.stroke,subs}}),+p); fs.writeFileSync(o,JSON.stringify(r)); console.log(r.length,'traços',r.reduce((s,x)=>s+x.subs.length,0),'contornos'); await b.close();
