import soundfile as sf,numpy as np
from supertonic import TTS
from lines import L
t=TTS(auto_download=True);tot=0
for v in ['F1']:
  for i,(s,_) in enumerate(L):
    w,d=t.synthesize(s,voice_style=t.get_voice_style(v),lang='ko',total_steps=16,speed=1.15,silence_duration=.15)
    sf.write(f'n_{v}_{i}.wav',w.squeeze(),t.sample_rate);print(v,i,round(float(np.ravel(d)[0]),2))
