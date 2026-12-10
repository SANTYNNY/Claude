"""Kit de sons PRÓPRIO do estilo Champions (síntese, nenhuma amostra dos episódios), seguindo 12-som-efeitos-e-musica.md.
Gera som/fx/CH-SOM-FXnn_*.wav (efeitos) e som/trilha/CH-SOM-Mnn_*.wav (loops de trilha no BPM/tom medidos).
Uso: python3 ferramentas/kit_som.py"""
import os, sys, wave, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); BIB = os.path.join(AQ, '..')
sys.path.insert(0, os.path.join(BIB, '..', 'videos', 'saida-neymar', 'build'))
from trilha import (SR, hz, t_, lp, hp, adsr, pluck, piano, rhodes, saw, pad, metal, flauta, baixo, bumbo, caixa, chimbal,
                    timpano, prato, reverb, soma, poe, ACORDES, ferrao)
rng = np.random.default_rng(12)
def ruido(n): return rng.standard_normal(n)
def grava(nome, x, alvo_db):
    """normaliza pelo RMS da parte audível (nível da tabela CH-SOM-MIX) e limita o pico em -1 dBFS"""
    x = np.asarray(x, float); v = x[np.abs(x) > np.abs(x).max() * 0.05]
    x = x * (10 ** (alvo_db / 20) / (np.sqrt(np.mean(v ** 2)) + 1e-9)); p = np.abs(x).max()
    if p > 0.89: x *= 0.89 / p
    os.makedirs(os.path.dirname(nome), exist_ok=True)
    w = wave.open(nome, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
FX = os.path.join(BIB, 'som', 'fx'); TR = os.path.join(BIB, 'som', 'trilha')
def env(n, a, d): tt = np.arange(n) / SR; return np.minimum(1, tt / max(a, 1e-4)) * np.exp(-tt * d)
# ------------------------------------------------------------------ efeitos (CH-SOM-FX)
def vidro():
    n = int(1.6 * SR); x = np.zeros(n)
    for k in range(28):                                         # cacos: pings agudos desafinados caindo
        f = rng.uniform(2500, 7500); i = int(rng.uniform(0, 0.9) ** 1.6 * SR); m = int(0.35 * SR)
        x[i:i + m] += np.sin(2 * np.pi * f * np.arange(m) / SR) * env(m, 0.001, rng.uniform(12, 30)) * rng.uniform(0.2, 0.6)
    x[:int(0.25 * SR)] += hp(ruido(int(0.25 * SR)), 3000) * env(int(0.25 * SR), 0.001, 18) * 1.4
    return reverb(x, 0.8, 0.2)
def talheres():
    n = int(0.9 * SR); x = np.zeros(n)
    for k in range(7):
        i = int(rng.uniform(0, 0.6) * SR); m = int(0.2 * SR); f = rng.uniform(1800, 4200)
        x[i:i + m] += (np.sin(2 * np.pi * f * np.arange(m) / SR) + 0.5 * np.sin(2 * np.pi * f * 2.76 * np.arange(m) / SR)) * env(m, 0.001, 35) * 0.5
    return x
def bip(d=0.6): tt = t_(d); return np.sin(2 * np.pi * 1000 * tt) * adsr(len(tt), 0.004, 0.01, 1.0, 0.004)
def telefone():
    x = np.zeros(int(2.4 * SR)); tt = t_(0.9)
    r = (np.sin(2 * np.pi * 480 * tt) + np.sin(2 * np.pi * 620 * tt)) * (np.sin(2 * np.pi * 20 * tt) > 0) * adsr(len(tt), 0.01, 0.01, 1, 0.02)
    poe(x, r * 0.4, 0); poe(x, r * 0.4, 1.3); return x
def passarinhos():
    x = np.zeros(int(2.5 * SR))
    for k in range(9):
        tt = t_(rng.uniform(0.08, 0.18)); f0 = rng.uniform(3000, 5000)
        f = f0 + 1200 * np.sin(np.pi * tt / tt[-1]); poe(x, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1]) * 0.3, rng.uniform(0, 2.2))
    return reverb(x, 1.2, 0.25)
def derrapagem():
    tt = t_(1.3); f = 900 - 250 * tt; s = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.02 * np.sin(2 * np.pi * 37 * tt))) / SR)
    x = (s * 0.5 + lp(hp(ruido(len(tt)), 600), 3500) * 0.6) * adsr(len(tt), 0.02, 0.1, 0.9, 0.4)
    return x
def relincho():
    tt = t_(1.4); f = 650 + 250 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt * 0.5) - 200 * tt
    x = sum((1 / k) * np.sin(2 * np.pi * np.cumsum(f * k) / SR) for k in range(1, 6)) * adsr(len(tt), 0.05, 0.1, 0.8, 0.4)
    return lp(x + 0.2 * lp(ruido(len(tt)), 2500) * adsr(len(tt), 0.05, 0.1, 0.8, 0.4), 4000)
def rajada():
    x = np.zeros(int(1.2 * SR))
    for k in range(7):
        m = int(0.12 * SR); poe(x, (lp(ruido(m), 2500) + np.sin(2 * np.pi * 90 * np.arange(m) / SR)) * env(m, 0.001, 40) * 0.8, k * 0.11)
    return x
def thunk():
    tt = t_(0.45); return (np.sin(2 * np.pi * (70 + 80 * np.exp(-tt * 25)) * tt) + lp(ruido(len(tt)), 800) * 0.4) * env(len(tt), 0.002, 14)
def risadinha():
    tt = t_(1.2); f = 260 + 40 * np.sin(2 * np.pi * 1.2 * tt)
    voz = sum((1 / k) * np.sin(2 * np.pi * np.cumsum(f * k) / SR) for k in range(1, 8))
    return lp(voz, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 6 * tt)) ** 2 * adsr(len(tt), 0.02, 0.1, 0.8, 0.3)
def faca():
    tt = t_(0.25); return hp(ruido(len(tt)), 2500) * env(len(tt), 0.002, 25) + np.sin(2 * np.pi * 3200 * tt) * env(len(tt), 0.001, 30) * 0.3
def plop():
    tt = t_(0.25); f = 300 + 900 * (tt / 0.25); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.002, 16)
def liquido():
    x = np.zeros(int(1.5 * SR))
    for k in range(40):
        tt = t_(0.05); f = rng.uniform(500, 1500) * (1 + 2 * tt / 0.05); poe(x, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.001, 60) * 0.3, rng.uniform(0, 1.4))
    return x + lp(ruido(len(x)), 1800) * 0.05
def chicote():
    tt = t_(0.5); fc = 400 + 5000 * (tt / 0.5) ** 2
    x = np.zeros(len(tt)); r = ruido(len(tt))
    for i in range(0, len(tt), 512): x[i:i + 512] = lp(r[i:i + 512], min(18000, fc[i]))
    return x * np.sin(np.pi * tt / 0.5) ** 2
def sting(tipo):
    b = np.zeros(int(3.5 * SR)); ferrao(b, 0.02, tipo); return b
EFEITOS = [('FX01_vidro_quebrando', vidro, -19), ('FX02_talheres', talheres, -24), ('FX03_bip_censura', bip, -22),
           ('FX04_telefone', telefone, -24), ('FX05_passarinhos', passarinhos, -28), ('FX06_derrapagem', derrapagem, -20),
           ('FX07_relincho', relincho, -21), ('FX08_rajada', rajada, -20), ('FX09_pancada_surda', thunk, -20),
           ('FX10_risadinha', risadinha, -24), ('FX11_faca', faca, -24), ('FX12_plop', plop, -22), ('FX13_liquido', liquido, -26),
           ('FX14_chicote_transicao', chicote, -24)]
# ------------------------------------------------------------------ trilhas (CH-SOM-M), 4 a 8 compassos em loop
def loop(bpm, comp, fn):
    be = 60 / bpm; d = be * 4 * comp; b = np.zeros(int((d + 2) * SR)); fn(b, be, comp)
    n = int(d * SR); x = b[:n].copy(); x[:len(b) - n] += b[n:]; return x       # cauda dobrada no começo: emenda sem clique
def M01(b, be, comp):                                       # tema 91 BPM Si maior: pop/hip hop, baixo forte, melodia de "festa"
    prog = [(71, 75, 78), (68, 71, 75), (64, 68, 71), (66, 70, 73)]; mel = [83, 82, 80, 78, 80, 82, 83, 85]
    for k in range(comp * 4):
        t = k * be; ch = prog[(k // 4) % 4]
        poe(b, bumbo(0.6), t) if k % 2 == 0 else poe(b, caixa(0.3), t)
        poe(b, bumbo(0.4), t + be * 0.75) if k % 4 == 1 else None
        for q in range(4): poe(b, chimbal(0.06 if q % 2 else 0.09), t + q * be / 4)
        if k % 4 == 0:
            poe(b, baixo(hz(ch[0] - 24), be * 1.5, 0.4), t); poe(b, baixo(hz(ch[0] - 24), be, 0.3), t + be * 2.5)
            for m in ch: poe(b, pad(hz(m), be * 4, 0.035), t)
        poe(b, soma(pluck(hz(mel[k % 8]), be * 0.9, 0.12), rhodes(hz(mel[k % 8]), be, 0.05)), t + (be / 2 if k % 2 else 0))
def M02(b, be, comp):                                       # batida fria 91 BPM Mi menor: só bateria e sub
    for k in range(comp * 4):
        t = k * be; poe(b, bumbo(0.7), t) if k % 2 == 0 else poe(b, caixa(0.35), t)
        for q in range(2): poe(b, chimbal(0.07), t + q * be / 2)
        if k % 8 == 0: poe(b, baixo(hz(40), be * 3, 0.45), t)
def M03(b, be, comp):                                       # cama cômica 124 BPM Ré menor: marimba/pizzicato saltitante
    seq = [62, 65, 69, 65, 64, 67, 70, 67, 62, 65, 69, 74, 73, 69, 64, 61]
    for k in range(comp * 8):
        t = k * be / 2; m = seq[k % 16]
        poe(b, soma(pluck(hz(m + 12), be * 0.4, 0.16), piano(hz(m + 24), be * 0.3, 0.05)), t)
        if k % 4 == 0: poe(b, pluck(hz(m - 12), be, 0.22), t)
        if k % 8 == 4: poe(b, metal(hz(m + 12), be * 0.6, 0.03, 3000), t)
def M04(b, be, comp):                                       # groove hip hop/reggae 96 BPM
    prog = ['Am7', 'D7', 'Gmaj7', 'Cmaj7']
    for k in range(comp * 4):
        t = k * be; ch = ACORDES[prog[(k // 4) % 4]]
        poe(b, bumbo(0.5), t) if k % 2 == 0 else poe(b, caixa(0.25), t)
        poe(b, chimbal(0.06), t + be / 2)
        for m in ch[1:]: poe(b, rhodes(hz(m), be * 0.3, 0.05), t + be / 2)          # contratempo (skank)
        if k % 4 == 0: poe(b, baixo(hz(ch[0] - 24), be * 2, 0.4), t)
def M05(b, be, comp):                                       # drama falso 72 BPM Lá menor: piano e cordas
    prog = ['Am', 'F', 'C', 'G']
    for k in range(comp * 4):
        t = k * be; ch = ACORDES[prog[(k // 4) % 4]]
        poe(b, piano(hz(ch[k % 3] + 12), be * 2, 0.15), t)
        if k % 4 == 0: poe(b, piano(hz(ch[0] - 12), be * 4, 0.14), t); [poe(b, pad(hz(m), be * 4, 0.04), t) for m in ch]
def M06(b, be, comp):                                       # orquestra épica 136 BPM Dó menor: metais e tímpanos
    prog = [(60, 63, 67), (56, 60, 63), (58, 62, 65), (55, 59, 62)]
    for k in range(comp * 4):
        t = k * be; ch = prog[(k // 4) % 4]
        if k % 2 == 0: poe(b, timpano(hz(ch[0] - 24), 0.35), t)
        if k % 4 == 0: [poe(b, metal(hz(m - 12), be * 3.6, 0.06, 1800), t) for m in ch]
        poe(b, pluck(hz(ch[k % 3]), be * 0.5, 0.12), t)
def M07(b, be, comp):                                       # rock de ação 120 BPM Mi: guitarra distorcida em power chord
    def guit(f, d): tt = t_(d); x = np.tanh(6 * (saw(f, tt) + saw(f * 1.5, tt))) ; return lp(x, 3000) * adsr(len(tt), 0.005, 0.05, 0.8, 0.05) * 0.12
    seq = [40, 40, 43, 45, 40, 40, 47, 45]
    for k in range(comp * 4):
        t = k * be; poe(b, bumbo(0.6), t); poe(b, caixa(0.3), t + be / 2) if k % 2 else None
        poe(b, guit(hz(seq[k % 8]), be * 0.45), t); poe(b, guit(hz(seq[k % 8]), be * 0.45), t + be / 2)
def M08(b, be, comp):                                       # eletrônica/disco 128 BPM Fá menor: bumbo quatro no chão
    prog = [(65, 68, 72), (61, 65, 68), (63, 67, 70), (60, 64, 67)]
    for k in range(comp * 4):
        t = k * be; ch = prog[(k // 4) % 4]; poe(b, bumbo(0.65), t); poe(b, chimbal(0.09), t + be / 2)
        if k % 2: poe(b, caixa(0.2), t)
        poe(b, baixo(hz(ch[0] - 24), be * 0.45, 0.35), t + be / 2)
        if k % 4 == 0: [poe(b, pad(hz(m), be * 4, 0.05), t) for m in ch]
TRILHAS = [('M01_tema_91bpm_Si', 91, 8, M01), ('M02_batida_fria_91bpm', 91, 4, M02), ('M03_cama_comica_124bpm', 124, 4, M03),
           ('M04_groove_96bpm', 96, 8, M04), ('M05_drama_falso_72bpm', 72, 4, M05), ('M06_orquestra_epica_136bpm', 136, 8, M06),
           ('M07_rock_acao_120bpm', 120, 4, M07), ('M08_festa_eletronica_128bpm', 128, 8, M08)]
if __name__ == '__main__':
    for nome, fn, db in EFEITOS: grava(os.path.join(FX, f'CH-SOM-{nome}.wav'), fn(), db)
    for nome, tipo in (('M09_sting_trombone_triste', 'trombone'), ('M09_sting_impacto', 'impacto'), ('M09_sting_dundun', 'dundun'),
                       ('M09_sting_boing', 'boing'), ('M09_sting_vinheta', 'vinheta')):
        grava(os.path.join(TR, f'CH-SOM-{nome}.wav'), sting(tipo), -22)
    for nome, bpm, comp, fn in TRILHAS: grava(os.path.join(TR, f'CH-SOM-{nome}.wav'), reverb(loop(bpm, comp, fn), 1.2, 0.15), -25)
    print('ok', len(EFEITOS), 'efeitos,', len(TRILHAS) + 5, 'trilhas/stings')
