import numpy as np,soundfile as sf,json,re
from script import S
SR=48000;rng=np.random.default_rng(3);cur=.0;st=[];cc=[];parts=[];ck=[]
W={'$84,000':24,'$120,000.':38,'7 years':12,'3:12 A.M.':18,'“FOR YOUR SILENCE”':22}
for i,(s,ch,pz) in enumerate(S):
  a,r=sf.read(f'l{i:02d}.wav',dtype='float32');n=int(len(a)*SR/r);a=np.interp(np.arange(n)*r/SR,np.arange(len(a)),a);k=np.where(abs(a)>.012)[0];a=a[max(0,k[0]-1200):k[-1]+4000]
  st.append(cur);parts.append((cur,a));L=len(a)/SR
  def w(c):
    p=c.replace('*','');b=next((v for q,v in W.items() if q in p),None);x=len(p) if b is None else b+len(p.replace(next(q for q in W if q in p),''));return x+(6 if p[-1:] in '.,”:' else 0)
  ws=[w(c) for c in ch];t=cur;cs=[]
  for c,x in zip(ch,ws):
    e=t+L*x/sum(ws);cs.append(t);cc.append([t,e,c]);t=e
  cc[-1][1]+=min(pz,.3);ck.append(cs);cur+=L+pz
end=cur;kb=st[9]+len(parts[9][1])/SR+.42;kn=[kb,kb+.27,kb+.54]
json.dump(dict(st=st+[end],cc=cc,kn=kn,rt=[max(1.25,ck[3][3]-st[3]),ck[3][4]-st[3],ck[3][7]-st[3]],sp=ck[11][3]-st[11]),open('t.json','w'))
N=int(end*SR);v=np.zeros(N);m=np.zeros(N);tt=np.arange(N)/SR
def add(b,t,x,g):
  i=int(t*SR);x=x[:max(0,N-i)];b[i:i+len(x)]+=g*x
for t,a in parts:add(v,t,a/np.sqrt(np.mean(a**2)),.11)
def T(d):return np.arange(int(d*SR))/SR
def lp(x,a):
  k=int(SR/a);k=max(3,k);return np.convolve(x,np.hanning(k)/np.hanning(k).sum(),'same')
def boom():
  t=T(1.4);return np.sin(2*np.pi*(38*t+7*(1-np.exp(-t*9))))*np.exp(-t*3.2)
def knock():
  t=T(.25);return (np.sin(2*np.pi*95*t)+.5*np.sin(2*np.pi*210*t))*np.exp(-t*30)+lp(rng.normal(size=len(t)),1800)*np.exp(-t*70)*2
def buzz():
  t=T(.42);return np.sign(np.sin(2*np.pi*152*t))*np.sin(2*np.pi*76*t)*np.hanning(len(t))**.3
def ding():
  t=T(.9);return (np.sin(2*np.pi*1318*t)+.6*np.sin(2*np.pi*1975*t)*(t>.09))*np.exp(-t*6)
def rise(d):
  t=T(d);x=lp(rng.normal(size=len(t)),2600);return x*(t/d)**2.5*3+.25*np.sin(2*np.pi*(120*t+160*t**2/d))*(t/d)**2
def whoosh():
  n=int(.3*SR);return lp(rng.normal(size=n),3500)*np.hanning(n)*3
def drag():
  t=T(4);return lp(rng.normal(size=len(t)),500)*(.6+.4*np.sin(2*np.pi*1*t))*np.minimum(1,t)*np.minimum(1,(4-t)*3)*4
dr=sum(np.sin(2*np.pi*f*tt+p)*(1+.35*np.sin(2*np.pi*q*tt)) for f,p,q in((36.7,0,.11),(55.1,1,.07),(73.6,2,.13),(110.4,.5,.05),(116.6,.2,.09)))*np.linspace(.6,1.25,N);m+=dr*.012+lp(rng.normal(size=N),700)*.02
# pulse bass + ticking, original minor motif
for k in np.arange(0,end,.6):
  if st[3]<=k<st[9]or k>=st[10]:
    t=T(.35);add(m,k,np.sin(2*np.pi*48*t)*np.exp(-t*14),.075)
    add(m,k+.3,lp(rng.normal(size=1200),6000)*np.exp(-np.arange(1200)/200),.02)
mot=[220,261.6,246.9,207.7]
for j,k in enumerate(np.arange(0,end-1,2.4)):
  t=T(2.4);add(m,k,(np.sin(2*np.pi*mot[j%4]*t)+.3*np.sin(2*np.pi*mot[j%4]*2.01*t))*np.exp(-t*1.8)*np.minimum(1,t*60),.022)
f=np.zeros(N);add(f,0,boom(),.2);add(f,0,buzz(),.05);add(f,.12,ding(),.045);add(f,ck[1][1],boom(),.16);add(f,st[4]+.05,buzz(),.07);add(f,st[4]+.3,ding(),.045);add(f,st[6],whoosh(),.05);add(f,st[6]+.8,drag(),.07);add(f,st[7],np.zeros(1),0)
add(f,st[8]-1.3,rise(1.3+ck[8][1]-st[8]),.05);add(f,ck[8][1],boom(),.26);add(f,ck[9][2],boom(),.14)
for x in kn:add(f,x,knock(),.3)
for x in J if False else [ck[3][3],ck[3][4],ck[3][7]]:add(f,x,knock(),.08)
add(f,ck[11][3],whoosh(),.06);add(f,st[12]+.3,boom(),.14);add(f,st[12]+1.05,boom(),.14)
env=lp(np.abs(v),12);env/=env.max();m*=1-.45*env
x=v+m+f;x=np.tanh(x*1.4)/1.4;sf.write('mix.wav',(x/max(1,abs(x).max()*1.02)).astype('float32'),SR);print([round(s,1) for s in st],round(end,1),[round(k,1) for k in kn])
