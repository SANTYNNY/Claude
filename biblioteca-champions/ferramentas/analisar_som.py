"""Análise do som dos vídeos de referência (fala, trilha e efeitos).
Uso: python3 analisar_som.py <slug> <audio.wav 32 kHz mono> <sed.npy> 
- sed.npy: saída quadro a quadro (100/s, 527 classes AudioSet) do detector PANNs Cnn14_DecisionLevelMax.
- fala: tempos das palavras em transcricoes/<slug>.json; cortes: dados/<slug>_planos.json.
Grava dados/som/<slug>.json e dados/som/<slug>_linha.png (linha do tempo: fala, trilha, efeitos, cortes)."""
import sys, os, json, csv, numpy as np, soundfile as sf, librosa
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); BIB = os.path.join(AQ, '..')
slug, wav, sedf = sys.argv[1:4]
LAB = [r[2] for r in csv.reader(open(os.path.expanduser('~/panns_data/class_labels_indices.csv')))][1:]
IX = {n: i for i, n in enumerate(LAB)}
a, sr = sf.read(wav, dtype='float32'); sed = np.load(sedf).astype(np.float32); N = len(sed); T = N / 100
# ---- fala (transcrição) e cortes
fala = np.zeros(N, bool)
for s in json.load(open(os.path.join(BIB, 'transcricoes', slug + '.json'))):
    for w in s.get('words', []): fala[int(max(0, w['t0'] - 0.08) * 100):int((w['t1'] + 0.08) * 100)] = True
cortes = [p['t0'] for p in json.load(open(os.path.join(BIB, 'dados', slug + '_planos.json')))['planos']][1:]
# ---- volume (dB RMS por 10 ms)
hop = sr // 100; rms = librosa.feature.rms(y=a, frame_length=hop * 4, hop_length=hop, center=True)[0][:N]
db = 20 * np.log10(rms + 1e-6); rms = np.pad(rms, (0, N - len(rms))); db = np.pad(db, (0, N - len(db)), constant_values=-120)
def sm(x, k): return np.convolve(x, np.ones(k) / k, 'same')
mus = sm(sed[:, IX['Music']], 100) > 0.22
# junta buracos curtos (<1,2 s) e tira trechos <1 s
def trechos(m, gap=120, minl=100):
    r = []; i = 0
    while i < len(m):
        if m[i]:
            j = i
            while j < len(m) and m[j]: j += 1
            r.append([i, j]); i = j
        else: i += 1
    out = []
    for s in r:
        if out and s[0] - out[-1][1] < gap: out[-1][1] = s[1]
        else: out.append(s)
    return [s for s in out if s[1] - s[0] >= minl]
INSTR = ['Piano', 'Electric piano', 'Organ', 'Synthesizer', 'Guitar', 'Electric guitar', 'Acoustic guitar', 'Bass guitar', 'Drum kit', 'Drum',
         'Snare drum', 'Bass drum', 'Hi-hat', 'Cymbal', 'Percussion', 'Glockenspiel', 'Xylophone', 'Marimba, xylophone', 'Vibraphone', 'Orchestra',
         'String section', 'Violin, fiddle', 'Pizzicato', 'Cello', 'Double bass', 'Brass instrument', 'Trumpet', 'Trombone', 'French horn',
         'Wind instrument, woodwind instrument', 'Flute', 'Clarinet', 'Saxophone', 'Harp', 'Bell', 'Tubular bells', 'Ukulele', 'Banjo', 'Accordion',
         'Harpsichord', 'Choir', 'Singing', 'Whistling', 'Scratching (performance technique)', 'Electronic music', 'Hip hop music', 'Pop music',
         'Rock music', 'Jazz', 'Funk', 'Classical music', 'Orchestra', 'Music for children', 'Theme music', 'Video game music', 'Christmas music',
         'Music of Latin America', 'Reggae', 'Disco', 'Soundtrack music', 'Background music', 'Lounge music', 'Ambient music', 'Dance music',
         'Techno', 'Dubstep', 'Trap music' if 'Trap music' in IX else 'Drum and bass']
HUMOR = ['Happy music', 'Funny music', 'Sad music', 'Tender music', 'Exciting music', 'Angry music', 'Scary music']
INSTR = [x for x in dict.fromkeys(INSTR) if x in IX]
KRUM_MA = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); KRUM_MI = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NOTAS = ['Dó', 'Dó#', 'Ré', 'Ré#', 'Mi', 'Fá', 'Fá#', 'Sol', 'Sol#', 'Lá', 'Lá#', 'Si']
def tom(y):
    c = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=2048).mean(1); best = (-9, '')
    for k in range(12):
        for perf, nome in ((KRUM_MA, 'maior'), (KRUM_MI, 'menor')):
            r = np.corrcoef(c, np.roll(perf, k))[0, 1]
            if r > best[0]: best = (r, f'{NOTAS[k]} {nome}')
    return best[1]
def corte_perto(t): return round(min((abs(t - c) for c in cortes), default=99), 2)
musicas = []
for i0, i1 in trechos(mus):
    y = a[i0 * hop:i1 * hop]; d = (i1 - i0) / 100
    bpm = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0]) if d > 4 else None
    so_mus = ~fala[i0:i1]; com_fala = fala[i0:i1]
    nivel_sem = float(np.median(db[i0:i1][so_mus])) if so_mus.sum() > 30 else None
    nivel_com = float(np.median(db[i0:i1][com_fala])) if com_fala.sum() > 30 else None
    m = sed[i0:i1]
    ins = sorted(((float(m[:, IX[n]].mean()), n) for n in INSTR), reverse=True)[:5]
    hum = sorted(((float(m[:, IX[n]].mean()), n) for n in HUMOR), reverse=True)[:3]
    musicas.append(dict(t0=round(i0 / 100, 2), t1=round(i1 / 100, 2), dur=round(d, 2), bpm=round(bpm) if bpm else None,
                        tom=tom(y) if d > 3 else None, inicio_perto_de_corte_s=corte_perto(i0 / 100), fim_perto_de_corte_s=corte_perto(i1 / 100),
                        fala_por_cima=round(float(com_fala.mean()), 2), db_sem_fala=nivel_sem and round(nivel_sem, 1), db_com_fala=nivel_com and round(nivel_com, 1),
                        instrumentos=[(n, round(v, 3)) for v, n in ins], humor=[(n, round(v, 3)) for v, n in hum]))
# ---- efeitos: classes que não são fala/música/ambiente, por janelas de 0,25 s
GEN = set(['Speech', 'Music', 'Male speech, man speaking', 'Female speech, woman speaking', 'Narration, monologue', 'Conversation',
           'Child speech, kid speaking', 'Speech synthesizer', 'Inside, small room', 'Inside, large room or hall', 'Inside, public space',
           'Outside, urban or manmade', 'Outside, rural or natural', 'Silence', 'Music of Asia', 'Singing', 'Rapping', 'Hip hop music', 'Pop music',
           'Musical instrument', 'Classical music', 'Music for children', 'Theme music', 'Angry music', 'Male singing', 'Female singing']) | set(INSTR) | set(HUMOR)
W = 25; mm = sed[:N // W * W].reshape(-1, W, 527).max(1)
efe = []
for i, n in enumerate(LAB):
    if n in GEN: continue
    on = mm[:, i] > 0.12
    k = 0
    while k < len(on):
        if on[k]:
            j = k
            while j < len(on) and on[j]: j += 1
            t = k * W / 100; efe.append(dict(t=round(t, 2), dur=round((j - k) * W / 100, 2), classe=n, prob=round(float(mm[k:j, i].max()), 2),
                                            durante_fala=bool(fala[int(t * 100):int(t * 100) + 25].any()), corte_perto_s=corte_perto(t)))
            k = j
        else: k += 1
efe.sort(key=lambda e: e['t'])
# ---- "chicotes" e batidas nas transições: subida rápida de energia larga (fluxo espectral) a ±0,4 s de um corte, fora da fala
S = np.abs(librosa.stft(a, n_fft=1024, hop_length=hop))[:, :N]; flux = np.r_[0, np.maximum(0, np.diff(np.log1p(S), axis=1)).sum(0)]
flux = np.pad(flux, (0, N - len(flux))); z = (flux - np.median(flux)) / (np.std(flux) + 1e-6)
cent = np.pad(librosa.feature.spectral_centroid(S=S, sr=sr)[0], (0, N))[:N]
trans = []
for c in cortes:
    i = int(c * 100); w0, w1 = max(0, i - 40), min(N, i + 40)
    k = w0 + int(np.argmax(z[w0:w1]))
    trans.append(dict(t=round(c, 2), pico_fluxo=round(float(z[k]), 1), centroide_hz=int(cent[k]), fala=bool(fala[w0:w1].any()),
                      musica_muda=bool(abs(int(mus[max(0, i - 50)]) - int(mus[min(N - 1, i + 50)]))), db_antes=round(float(np.median(db[max(0, i - 50):i])), 1),
                      db_depois=round(float(np.median(db[i:i + 50])), 1)))
# ---- resumo
silencio = float((db < -45).mean())
res = dict(video=slug, dur_s=round(T, 1), fala_frac=round(float(fala.mean()), 3), musica_frac=round(float(mus.mean()), 3),
           musica_e_fala_juntas_frac=round(float((mus & fala).mean()), 3), silencio_frac=round(silencio, 3),
           db_fala_mediana=round(float(np.median(db[fala])), 1), db_so_musica_mediana=round(float(np.median(db[mus & ~fala])), 1) if (mus & ~fala).sum() else None,
           n_trechos_musica=len(musicas), n_efeitos=len(efe), musicas=musicas, efeitos=efe, cortes=trans)
json.dump(res, open(os.path.join(BIB, 'dados', 'som', slug + '.json'), 'w'), ensure_ascii=False, indent=1)
# ---- linha do tempo
L = 1800; Hh = 150; img = Image.new('RGB', (L + 160, Hh), (250, 248, 240)); d = ImageDraw.Draw(img)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
except Exception: f = None
def x(t): return 150 + int(t / T * L)
for lab_, yy, m, cor in (('fala', 20, fala, (60, 110, 200)), ('trilha', 50, mus, (220, 150, 40))):
    d.text((8, yy), lab_, fill=(30, 30, 30), font=f)
    for i0, i1 in trechos(m, 1, 1): d.rectangle([x(i0 / 100), yy, x(i1 / 100), yy + 18], fill=cor)
d.text((8, 80), 'efeitos', fill=(30, 30, 30), font=f)
for e in efe: d.rectangle([x(e['t']), 80, x(e['t'] + e['dur']) + 1, 98], fill=(200, 50, 60))
d.text((8, 110), 'cortes', fill=(30, 30, 30), font=f)
for c in cortes: d.line([x(c), 108, x(c), 128], fill=(40, 40, 40))
for s in range(0, int(T), 30): d.text((x(s), 133), f'{s // 60}:{s % 60:02d}', fill=(90, 90, 90), font=f)
img.save(os.path.join(BIB, 'dados', 'som', slug + '_linha.png'))
print(slug, 'trilha', res['musica_frac'], 'fala', res['fala_frac'], 'trechos', len(musicas), 'efeitos', len(efe))
