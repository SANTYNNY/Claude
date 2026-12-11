import sys, json, numpy as np, wave
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1)
for line in open('lista.txt'):
    k,f=line.strip().split('|')
    segs,info=m.transcribe(np.frombuffer(wave.open(f'wav/{k}.wav').readframes(10**9),np.int16).astype(np.float32)/32768,language='en',vad_filter=True,word_timestamps=False)
    out=[dict(t0=round(s.start,2),t1=round(s.end,2),txt=s.text.strip()) for s in segs]
    json.dump(out,open(f'tr/{k}.json','w'),indent=0,ensure_ascii=False)
    with open(f'tr/{k}.txt','w') as fh:
        for s in out: fh.write(f"[{s['t0']:7.2f}-{s['t1']:7.2f}] {s['txt']}\n")
    print(k,len(out),flush=True)
