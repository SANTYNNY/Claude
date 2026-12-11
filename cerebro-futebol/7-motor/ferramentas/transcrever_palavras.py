"""Transcreve a narração com o tempo de cada palavra (para cortar os planos na palavra).
Uso: python3 transcrever_palavras.py <narracao.mp3> <saida.json> ["Nomes, Próprios, Para, Ajudar"]"""
import sys, json, subprocess
import numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
aud = np.frombuffer(raw, np.float32)
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(aud, language='pt', word_timestamps=True, initial_prompt=sys.argv[3] if len(sys.argv) > 3 else None)
W = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
json.dump(W, open(sys.argv[2], 'w'), ensure_ascii=False)
print(len(W), 'palavras')
