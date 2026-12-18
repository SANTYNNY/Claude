"""Limpa a narração da aula: tira ruído de fundo, chiado e respiração alta, deixa a voz clara e no volume certo.
uso: python3 limpar_voz.py <narracao-original.mp3> <narracao.mp3>

1. Demucs (htdemucs) separa só a voz (tira ruído de ambiente, eco e qualquer música de fundo).
2. ffmpeg: passa-alta 75 Hz, passa-baixa 15 kHz, dois redutores de ruído (afftdn), porta de ruído suave nas pausas,
   de-esser, equalização leve (menos "embolado", mais presença), compressor 2,2:1 e loudnorm −16 LUFS.
Resultado medido na aula do Claude: chão de ruído nas pausas de ~−38 dB para ~−62 dB.
"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, torch
from demucs.pretrained import get_model
from demucs.apply import apply_model

ent, sai = sys.argv[1], sys.argv[2]
tmp = tempfile.mkdtemp()
wav = os.path.join(tmp, 'ent.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ent, '-ac', '2', '-ar', '44100', wav], check=True)
m = get_model('htdemucs'); m.eval()
x, sr = sf.read(wav, dtype='float32')
with torch.no_grad():
    out = apply_model(m, torch.tensor(x.T)[None], split=True, overlap=0.1, progress=False)[0]
voz = out[m.sources.index('vocals')].numpy().T
vw = os.path.join(tmp, 'voz.wav'); sf.write(vw, voz, sr)
filtro = ','.join([
    'highpass=f=75', 'lowpass=f=15000',
    'afftdn=nr=20:nf=-40:tn=1', 'afftdn=nr=8:nf=-45',
    'agate=threshold=0.03:ratio=4:range=0.08:attack=8:release=180',
    'deesser=i=0.35',
    'equalizer=f=220:t=q:w=1:g=-2', 'equalizer=f=3200:t=q:w=1.2:g=2', 'equalizer=f=9000:t=q:w=1:g=1',
    'acompressor=threshold=0.12:ratio=2.2:attack=10:release=150:makeup=2',
    'loudnorm=I=-16:TP=-1.5:LRA=9',
])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vw, '-af', filtro, '-ar', '44100', '-ac', '1', '-b:a', '256k', sai], check=True)
print('voz limpa:', sai)
