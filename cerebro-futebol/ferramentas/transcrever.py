import sys, json, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for name in sys.argv[1:]:
    segs,info=m.transcribe(sf.read(f'audio/{name}.wav',dtype='float32')[0],language='pt',word_timestamps=True,vad_filter=True,beam_size=5)
    out=[]
    for s in segs:
        out.append({'ini':round(s.start,2),'fim':round(s.end,2),'texto':s.text.strip(),'palavras':[[round(w.start,2),round(w.end,2),w.word.strip()] for w in (s.words or [])]})
    json.dump(out,open(f'out/dados/{name}_transcricao.json','w'),ensure_ascii=False,indent=0)
    with open(f'out/dados/{name}_transcricao.txt','w') as f:
        for s in out: f.write(f"[{int(s['ini']//60):02d}:{s['ini']%60:05.2f}] {s['texto']}\n")
    print(name,'ok',len(out),flush=True)
