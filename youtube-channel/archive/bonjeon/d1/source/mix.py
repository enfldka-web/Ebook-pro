import numpy as np,soundfile as sf,json
from lines import L
SR=44100;st=[];cur=0.05;parts=[]
for i in range(len(L)):
  a,r=sf.read(f'n_F1_{i}.wav',dtype='float32');n=int(len(a)*SR/r);a=np.interp(np.arange(n)*r/SR,np.arange(len(a)),a)
  k=np.where(abs(a)>.01)[0];a=a[max(0,k[0]-1500):k[-1]+4000];st.append(cur if i else 0);parts.append((cur,a));cur+=len(a)/SR+.22
end=cur+.5;N=int(end*SR);m=np.zeros(N);rng=np.random.default_rng(1)
def add(t,x,g):
  i=int(t*SR);x=x[:max(0,N-i)];m[i:i+len(x)]+=g*x
for t,a in parts:add(t,a/np.sqrt(np.mean(a**2))*.1,1)
def tick():
  t=np.arange(int(.03*SR))/SR;return np.sin(2*np.pi*2100*t)*np.exp(-t*180)
def thud():
  t=np.arange(int(.22*SR))/SR;return np.sin(2*np.pi*(70*t+2.5*(1-np.exp(-t*30))))*np.exp(-t*18)
def swish():
  n=int(.16*SR);return np.convolve(rng.normal(size=n),np.ones(9)/9,'same')*np.hanning(n)
for s in st[1:]:add(s-.05,swish(),.07)
for k in range(14):add(.2+k*.13,tick(),.03)
for s,t in((0,2.3),(1,1.6),(2,2.95),(3,5.7),(4,.5),(4,3.4),(5,4.6),(5,5.5)):add(st[s]+t,thud(),.16)
for k in range(8):add(st[5]+k*.13,tick(),.03)
sf.write('mix.wav',(m/max(1,abs(m).max()*1.05)).astype('float32'),SR);json.dump({'st':st+[end],'caps':[c for _,c in L]},open('d1/t.json','w'));print([round(x,2) for x in st],round(end,2))
