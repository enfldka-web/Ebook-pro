import sys,soundfile as sf,numpy as np
sys.path.insert(0,'.')
from supertonic import TTS
from script import S
t=TTS(auto_download=True);sr=t.sample_rate
def f0(w):
  o=[]
  for i in range(0,len(w)-2048,2048):
    x=w[i:i+2048]
    if x.std()<.02:continue
    c=np.correlate(x,x,'full')[2047:];a,b=int(sr/250),int(sr/60);k=a+c[a:b].argmax();o.append(sr/k)
  return np.median(o)
best=None
for v in ['M1','M2','M3','M4','M5']:
  w,_=t.synthesize(S[0][0],voice_style=t.get_voice_style(v),lang='en',total_steps=12,speed=1.1);p=f0(w.squeeze());print(v,round(p))
  if best is None or p<best[0]:best=(p,v)
v=best[1];print('use',v)
for i,(s,_,_) in enumerate(S):
  w,d=t.synthesize(s,voice_style=t.get_voice_style(v),lang='en',total_steps=20,speed=1.12,silence_duration=.12);sf.write(f'l{i:02d}.wav',w.squeeze(),sr)
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
for i in range(len(S)):
  a,r=sf.read(f'l{i:02d}.wav',dtype='float32');n=int(len(a)*16000/r);a=np.interp(np.arange(n)*r/16000,np.arange(len(a)),a).astype('float32')
  print(i,round(len(a)/16000,2),''.join(x.text for x in m.transcribe(a,language='en',beam_size=2)[0]))
