import sys, json
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
for src, out in zip(sys.argv[1::2], sys.argv[2::2]):
    import numpy as np, wave; wf=wave.open(src); aud=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
    segs, info = m.transcribe(aud, word_timestamps=True, vad_filter=True, language='en')
    res = []
    for s in segs:
        res.append(dict(t0=round(s.start,2), t1=round(s.end,2), text=s.text.strip(),
                        words=[dict(w=w.word, t0=round(w.start,2), t1=round(w.end,2)) for w in s.words]))
    json.dump(res, open(out,'w'), ensure_ascii=False, indent=1)
    print(out, len(res), flush=True)
