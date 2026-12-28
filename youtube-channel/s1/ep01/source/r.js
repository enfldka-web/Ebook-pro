const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');const [,,mode,k,n]=process.argv;(async()=>{
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.css':'text/css'}[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('C',m.text()));
await p.goto(`http://localhost:${srv.address().port}/index.html`);await p.waitForFunction(()=>window.ready,null,{timeout:20000});const j=JSON.parse(fs.readFileSync(__dirname+'/t.json'));await p.evaluate(j=>setup(j),j);
const shot=async(t,f)=>{await p.evaluate(t=>seek(t),t);await p.screenshot({path:f,type:'jpeg',quality:92})};const T0=Date.now();
if(mode=='pv'){const L=(k||'').split(',').filter(Boolean).map(Number);const ts=L.length?L:[.5,2.5,5.5,8.2,12,19.3,22.5,27,30,32.3,34.2,36,37];let i=0;for(const t of ts)await shot(t,`${__dirname}/pv/${String(i++).padStart(2,'0')}.jpg`);console.log('ms/frame',(Date.now()-T0)/ts.length)}
else{const N=+(process.argv[6]||Math.floor(j.st[13]*30));for(let i=+(process.argv[5]||0)+ +k;i<N;i+=+n)await shot(i/30,`${__dirname}/fr/${String(i).padStart(5,'0')}.jpg`)}
await b.close();srv.close()})()
