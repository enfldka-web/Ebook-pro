const {chromium}=require('playwright'),fs=require('fs');const [,,mode,k,n]=process.argv;(async()=>{
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/d1/i.html');
const j=JSON.parse(fs.readFileSync(__dirname+'/d1/t.json'));await p.evaluate(async j=>{init(j.st,j.caps);seek(0);await document.fonts.ready;await Promise.all([600,700,900].map(w=>document.fonts.load(w+' 40px P','가')))},j);
if(mode=='pv'){let i=0;for(let s=0;s<7;s++)for(const f of [.35,.93]){const t=j.st[s]+(j.st[s+1]-j.st[s])*f;await p.evaluate(t=>seek(t),t);await p.screenshot({path:`${__dirname}/pv${String(i++).padStart(2,'0')}.jpg`,type:'jpeg',quality:85})}}
else{const N=Math.floor(j.st[7]*30);for(let i=+k;i<N;i+=+n){await p.evaluate(t=>seek(t),i/30);await p.screenshot({path:`${__dirname}/fr/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:94})}}
await b.close()})()
