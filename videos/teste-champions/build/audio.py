"""Mixa as falas no tempo de cada plano + trilha leve sintetizada (sitcom, -24 dB) + porta."""
import json, subprocess, numpy as np, wave
SR = 48000
lt = json.load(open('../audio/linha_do_tempo.json'))
dur = sum(x['quadros'] for x in lt) / 24
mix = np.zeros(int(dur * SR) + SR)
def le(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
for x in lt:
    for cod, s in x['falas']:
        a = le(f'../audio/{cod}.mp3'); i = int((x['inicio'] + s) * SR)
        mix[i:i + len(a)] += a * 0.95
# trilha: baixo + pizzicato em Fá maior, 112 bpm, bem baixinha
bpm = 112; beat = 60 / bpm; t = np.arange(len(mix)) / SR
mus = np.zeros_like(mix)
prog = [(53, [65, 69, 72]), (50, [62, 65, 69]), (46, [58, 62, 65]), (48, [60, 64, 67])]
def nota(m, d, amp, dec):
    n = int(d * SR); tt = np.arange(n) / SR; f = 440 * 2 ** ((m - 69) / 12)
    return amp * np.exp(-tt * dec) * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
b = 0
while b * beat < dur:
    root, ch = prog[(b // 4) % 4]
    i = int(b * beat * SR)
    seg = nota(root - 12 if b % 2 == 0 else root, beat, 0.5, 5); mus[i:i + len(seg)] += seg[:len(mus) - i]
    for k, m in enumerate(ch if b % 2 else ch[::-1]):
        j = int((b * beat + k * beat / 3) * SR)
        if j < len(mus):
            s2 = nota(m, beat / 2, 0.22, 14); mus[j:j + len(s2)] += s2[:len(mus) - j]
    b += 1
mus *= 10 ** (-24 / 20) / max(1e-6, np.abs(mus).max()) * 1.0
# a trilha baixa um pouco durante a reação muda e some no final
p5 = next(x for x in lt if x['plano'] == 'p5')
env = np.ones_like(mus); fim = int(dur * SR)
env[fim - SR:fim] = np.linspace(1, 0, SR); env[fim:] = 0
mix += mus * env
# porta abrindo (clique + rangido curto) no plano 2
p2 = next(x for x in lt if x['plano'] == 'p2'); i = int((p2['inicio'] + 0.1) * SR)
n = int(0.45 * SR); tt = np.arange(n) / SR
creak = 0.12 * np.sin(2 * np.pi * (180 + 90 * np.sin(2 * np.pi * 7 * tt)) * tt) * np.exp(-tt * 4) * (np.random.rand(n) * 0.5 + 0.5)
mix[i:i + n] += creak
mix = mix[:int(dur * SR)]
mix *= 0.89 / max(1e-6, np.abs(mix).max())
w = wave.open('../audio/mix.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('mix', round(dur, 2), 's')
