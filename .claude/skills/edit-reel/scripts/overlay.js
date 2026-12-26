// node overlay.js <workdir> : one PNG per distinct state, linked into a 30 fps sequence
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const W=path.resolve(process.argv[2]),P=JSON.parse(fs.readFileSync(W+'/plan.json'));
const N=P.frames,S=[];for(let f=0;f<N;f++){const t=(f+.5)/30,at=l=>l.findIndex(x=>t>=x.a&&t<x.b),c=at(P.captions),v=at(P.visuals);let k=6;
if(v>=0){const V=P.visuals[v],q=P.visuals[v-1];if(!(q&&V.type=='scene'&&q.type=='scene'&&q.title==V.title))k=Math.min(6,f-Math.ceil(V.a*30-.5)+1)}S.push({key:c+'_'+v+'_'+k,c,v,k})}
(async()=>{for(const d of['fr','sq']){fs.rmSync(W+'/'+d,{recursive:true,force:true});fs.mkdirSync(W+'/'+d)}
const b=await chromium.launch(),u=[...new Map(S.map(s=>[s.key,s])).values()];let i=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'overlay.html'));
await p.evaluate(()=>Promise.all([700,900].flatMap(w=>['ا','A'].map(t=>document.fonts.load(w+' 40px C',t)))));
while(i<u.length){const s=u[i++];await p.evaluate(a=>show(...a),[P.visuals[s.v]||null,s.c<0?'':P.captions[s.c].text,s.k/6,'file://'+W,P.dir]);await p.screenshot({path:`${W}/fr/${s.key}.png`,omitBackground:true})}}));
S.forEach((s,n)=>fs.symlinkSync(`../fr/${s.key}.png`,`${W}/sq/${String(n).padStart(5,'0')}.png`));await b.close()})().catch(e=>{console.error(e.message);process.exit(1)})
