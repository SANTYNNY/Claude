"""Transcreve a narração da aula com tempo por palavra (para sincronizar as cenas com a fala).
uso: python3 transcrever.py <narracao.mp3|wav> <saida_dir>
gera: palavras.json ([{w,s,e}]), frases.txt (uma frase por linha com tempos) — base para escrever o roteiro.js
requer: pip install faster-whisper
"""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

arq, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', arq, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'])
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768  # passa o áudio já decodificado (evita bug do decodificador do faster-whisper)
m = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, language='pt', word_timestamps=True)
pal, linhas = [], []
for s in segs:
    for w in s.words:
        pal.append({'w': w.word.strip(), 's': round(w.start, 2), 'e': round(w.end, 2)})
    linhas.append(f'[{s.start:7.2f} – {s.end:7.2f}] {s.text.strip()}')
    print(linhas[-1], flush=True)
json.dump(pal, open(os.path.join(out, 'palavras.json'), 'w'), ensure_ascii=False)
open(os.path.join(out, 'frases.txt'), 'w').write('\n'.join(linhas) + '\n')
print(f'{len(pal)} palavras, {pal[-1]["e"] if pal else 0:.1f} s, {60 * len(pal) / max(1, pal[-1]["e"] if pal else 1):.0f} palavras/min')
