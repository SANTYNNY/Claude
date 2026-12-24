"""Gera a biblioteca de sons do estilo "aula motion" (sintetizados, sem direitos autorais).
uso: python3 sons.py  -> grava cerebro-aula/sons/*.wav (44,1 kHz, estéreo)

Efeitos (SFX-xx) e trilhas (TRI-xx) descritos em cerebro-aula/4-som.md.
As trilhas daqui são "de trabalho": funcionam, mas uma faixa livre de direitos de boa qualidade
(mesmo clima e ~120 BPM) pode substituir qualquer uma delas no roteiro (campo som.trilhas[].arquivo).
"""
import numpy as np, wave, os
SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sons')
rng = np.random.default_rng(7)


def save(nome, x, st=None):
    x = np.asarray(st if st is not None else x, dtype=np.float64)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    pk = np.abs(x).max() or 1
    x = x / pk * 0.89
    with wave.open(os.path.join(OUT, nome + '.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a, r, curva=3):
    e = np.ones(n); ai = max(1, int(a * SR)); ri = max(1, int(r * SR))
    e[:ai] = np.linspace(0, 1, ai) ** 2
    e[-ri:] *= np.linspace(1, 0, ri) ** curva
    return e


def bandpass(x, f_lo, f_hi):
    """filtro passa-faixa variável no tempo (f_lo/f_hi podem ser arrays), feito por blocos FFT."""
    out = np.zeros_like(x); B = 1024; hop = 512; win = np.hanning(B)
    f = np.fft.rfftfreq(B, 1 / SR)
    for i in range(0, len(x) - B, hop):
        lo = f_lo[i] if np.ndim(f_lo) else f_lo; hi = f_hi[i] if np.ndim(f_hi) else f_hi
        X = np.fft.rfft(x[i:i + B] * win)
        m = np.exp(-0.5 * (np.log2(np.maximum(f, 1) / np.sqrt(lo * hi)) / (0.5 * np.log2(hi / lo) + .3)) ** 2)
        out[i:i + B] += np.fft.irfft(X * m) * win
    return out


def ruido(d):
    return rng.standard_normal(int(d * SR))


def pan(x, de, ate):
    p = np.linspace(de, ate, len(x)); return np.stack([x * np.cos((p + 1) * np.pi / 4), x * np.sin((p + 1) * np.pi / 4)], 1)


def whoosh(d=0.55, f0=300, f1=4000, pico=0.45):
    n = int(d * SR); k = np.linspace(0, 1, n)
    curva = np.where(k < pico, (k / pico) ** 2, 1 - np.clip((k - pico) / (1 - pico), 0, 1) ** 0.6)
    fc = f0 + (f1 - f0) * curva
    x = bandpass(ruido(d), fc * 0.6, fc * 1.6) * (0.15 + curva) * env(n, .02, .2)
    return x


def gerar_sfx():
    # SFX-01 whoosh médio (troca de cena "subir"/"lado")
    w = whoosh(); save('whoosh', None, pan(w, -.6, .6))
    # SFX-02 whoosh curto (entrada de cartão/elemento)
    w = whoosh(.3, 600, 6000, .5) * .7; save('whoosh-curto', None, pan(w, .3, -.3))
    # SFX-03 riser (subida de tensão de 1,6 s, termina no corte)
    d = 1.6; n = int(d * SR); k = np.linspace(0, 1, n); tt = t_(d)
    fr = 180 * 2 ** (k * 3.2); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = (np.sin(ph) * .25 + bandpass(ruido(d), 400 + 5000 * k ** 2, 1500 + 9000 * k ** 2) * .9) * k ** 2.2 * env(n, .05, .015, 1)
    save('riser', x)
    # SFX-04 impacto (sub + estalo + cauda), usado na "orbe" e em palavras gigantes
    d = 1.4; tt = t_(d); n = len(tt)
    sub = np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 3.2)
    est = bandpass(ruido(d), 1500, 9000) * np.exp(-tt * 40) * .6
    cauda = bandpass(ruido(d), 200, 2500) * np.exp(-tt * 4) * .12
    save('impacto', sub + est + cauda)
    # SFX-05 clique de interface
    d = .08; tt = t_(d); x = (np.sin(2 * np.pi * 2400 * tt) * .5 + bandpass(ruido(d), 2500, 9000)) * np.exp(-tt * 140)
    save('clique', x)
    # SFX-06 pop (ícone/selo aparecendo)
    d = .16; tt = t_(d); f = 520 + 600 * np.exp(-tt * 45); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30)
    save('pop', x)
    # SFX-07 digitação (2 s de teclas, use em loop curto sob o chat)
    d = 2.0; x = np.zeros(int(d * SR)); tpos = 0.0
    while tpos < d - .05:
        i = int(tpos * SR); m = int(.03 * SR); tk = t_(.03)
        x[i:i + m] += (bandpass(ruido(.03), 1800, 7000) * .7 + np.sin(2 * np.pi * rng.uniform(900, 1400) * tk) * .3) * np.exp(-tk * 260) * rng.uniform(.5, 1)
        tpos += rng.uniform(.055, .11)
    save('digitar', x)
    # SFX-08 ding de sucesso (check verde)
    d = 1.0; tt = t_(d); x = (np.sin(2 * np.pi * 1318.5 * tt) + .6 * np.sin(2 * np.pi * 1975.5 * tt) + .2 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 5) * env(len(tt), .003, .1)
    save('ding', x)
    # SFX-09 brilho (cintilar curto para o "feixe" de luz)
    d = .9; tt = t_(d); x = sum(np.sin(2 * np.pi * f * tt + rng.uniform(0, 6)) * np.exp(-((tt - o) * 14) ** 2) for f, o in [(2637, .1), (3136, .22), (3520, .34), (4186, .46), (5274, .58)]) * .5
    save('brilho', x)
    # SFX-10 contador (ticks rápidos para números subindo)
    d = .9; x = np.zeros(int(d * SR))
    for j, tp in enumerate(np.linspace(0, .8, 14) ** 1.3):
        i = int(tp * SR); tk = t_(.02); x[i:i + len(tk)] += np.sin(2 * np.pi * (1800 + 40 * j) * tk) * np.exp(-tk * 300)
    save('contador', x)
    # SFX-11 apagar/erro (som curto e grave para o X vermelho)
    d = .35; tt = t_(d); x = (np.sign(np.sin(2 * np.pi * 150 * tt)) * .3 + np.sin(2 * np.pi * 110 * tt)) * np.exp(-tt * 9)
    save('erro', bandpass(x, 80, 1600))


# ---------------- trilhas (TRI-xx): 122 BPM, Ré maior, como a referência ----------------
BPM = 122; BEAT = 60 / BPM
NOTA = lambda m: 440 * 2 ** ((m - 69) / 12)


def pluck(f, d, br=0.5):
    tt = t_(d); s = sum((1 / h) * np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (6 + h * 4 * br)) for h in range(1, 6))
    return s * env(len(tt), .004, .05)


def pad(f, d):
    tt = t_(d); s = sum(np.sin(2 * np.pi * f * dt * tt + ph) for dt, ph in [(1, 0), (1.004, 1), (.996, 2), (2.002, .5)]) / 4
    return s * env(len(tt), .6, .8, 1.5)


def baixo(f, d):
    tt = t_(d); return (np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 2.5) * env(len(tt), .005, .08)


def kick():
    tt = t_(.35); return np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-tt * 30)) / SR) * np.exp(-tt * 9)


def hat():
    d = .05; return bandpass(ruido(d), 7000, 14000) * np.exp(-t_(d) * 90) * .35


def poe(buf, x, t, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x));
    if i < len(buf): buf[i:j] += x[:j - i] * g


def trilha(tipo, compassos=16):
    d = compassos * 4 * BEAT; L = np.zeros(int(d * SR) + SR); Rr = np.zeros_like(L)
    prog = [(62, [62, 66, 69, 74]), (59, [59, 62, 66, 71]), (55, [55, 59, 62, 67]), (57, [57, 61, 64, 69])]  # D Bm G A
    for c in range(compassos):
        raiz, acorde = prog[c % 4]; t0 = c * 4 * BEAT
        if tipo in ('animada', 'neutra'):
            for a in acorde[:3]:
                p = pad(NOTA(a), 4 * BEAT) * (.10 if tipo == 'animada' else .16); poe(L, p, t0); poe(Rr, p, t0)
            poe(L, baixo(NOTA(raiz - 24), 2 * BEAT) * .55, t0); poe(Rr, baixo(NOTA(raiz - 24), 2 * BEAT) * .55, t0)
            poe(L, baixo(NOTA(raiz - 24), 1.5 * BEAT) * .45, t0 + 2.5 * BEAT); poe(Rr, baixo(NOTA(raiz - 24), 1.5 * BEAT) * .45, t0 + 2.5 * BEAT)
            padrao = [0, 2, 1, 3, 2, 1, 3, 2] if tipo == 'animada' else [0, 2, 1, 3]
            passo = BEAT / 2 if tipo == 'animada' else BEAT
            for k, idx in enumerate(padrao):
                n = acorde[idx] + 12; pl = pluck(NOTA(n), .5) * .22; pp = .35 * np.sin(k)
                poe(L, pl * (1 - pp), t0 + k * passo); poe(Rr, pl * (1 + pp), t0 + k * passo)
            if tipo == 'animada':
                for b in range(4):
                    poe(L, kick() * .5, t0 + b * BEAT); poe(Rr, kick() * .5, t0 + b * BEAT)
                    poe(L, hat(), t0 + b * BEAT + BEAT / 2); poe(Rr, hat() * .8, t0 + b * BEAT + BEAT / 2)
        elif tipo == 'tensao':  # só grave pulsando + drone, sem melodia (como 0:10–0:22 da referência)
            dr = pad(NOTA(38), 4 * BEAT) * .5; poe(L, dr, t0); poe(Rr, dr, t0)
            for b in range(4):
                g = baixo(NOTA(26), BEAT * .9) * .8; poe(L, g, t0 + b * BEAT); poe(Rr, g, t0 + b * BEAT)
            poe(L, kick() * .35, t0); poe(Rr, kick() * .35, t0)
    x = np.stack([L, Rr], 1)[:int(d * SR)]
    # emenda sem clique para tocar em loop
    f = int(.05 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    save('trilha-' + tipo, None, x)


# ---------------- TRI-04 "aula": lo-fi calmo, 82 BPM, piano elétrico + baixo macio + bateria escovada ----------------
def rhodes(f, d):
    tt = t_(d)
    s = np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3) + .08 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 6)
    trem = 1 + .12 * np.sin(2 * np.pi * 4.2 * tt)
    return s * trem * np.exp(-tt * .9) * env(len(tt), .012, .35, 2)


def trilha_aula(compassos=16, nome='aula', bateria=True):
    bpm = 82; bt = 60 / bpm; d = compassos * 4 * bt
    L = np.zeros(int(d * SR) + SR); Rr = np.zeros_like(L)
    prog = [(53, [57, 60, 64, 65]), (52, [55, 59, 62, 64]), (50, [53, 57, 60, 62]), (48, [52, 55, 59, 60])]  # Fmaj7 Em7 Dm7 Cmaj7
    for c in range(compassos):
        raiz, ac = prog[c % 4]; t0 = c * 4 * bt
        for j, n in enumerate(ac):  # acorde dedilhado bem de leve (strum)
            r = rhodes(NOTA(n), 3.6 * bt) * .09; dl = j * .018
            poe(L, r * (1.1 - j * .1), t0 + dl); poe(Rr, r * (.8 + j * .1), t0 + dl)
        if c % 2 == 1:  # resposta suave no "e" do 3
            for j, n in enumerate(ac[1:]):
                r = rhodes(NOTA(n + 12), 1.2 * bt) * .035; poe(L, r, t0 + 2.5 * bt + j * .02); poe(Rr, r, t0 + 2.5 * bt + j * .02)
        b1 = baixo(NOTA(raiz - 12), 1.8 * bt) * .32; poe(L, b1, t0); poe(Rr, b1, t0)
        b2 = baixo(NOTA(raiz - 12), 1.2 * bt) * .22; poe(L, b2, t0 + 2.5 * bt); poe(Rr, b2, t0 + 2.5 * bt)
        if bateria:
            for b in range(4):
                if b in (0, 2): k = kick() * .28; poe(L, k, t0 + b * bt + (.5 * bt if b == 2 and c % 2 else 0)); poe(Rr, k, t0 + b * bt)
                if b in (1, 3):
                    sn = bandpass(ruido(.18), 900, 5000) * np.exp(-t_(.18) * 22) * .16; poe(L, sn, t0 + b * bt); poe(Rr, sn * .9, t0 + b * bt)
                for sw in (0, .62):
                    h = hat() * .22; poe(L, h * .7, t0 + (b + sw) * bt); poe(Rr, h, t0 + (b + sw) * bt)
    x = np.stack([L, Rr], 1)[:int(d * SR)]
    # calor: corta agudos (passa-baixa simples em 2 polos)
    from numpy.fft import rfft, irfft
    for ch in range(2):
        X_ = rfft(x[:, ch]); fr = np.fft.rfftfreq(len(x), 1 / SR); X_ *= 1 / np.sqrt(1 + (fr / 4200) ** 4); x[:, ch] = irfft(X_, len(x))
    f = int(.05 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    save('trilha-' + nome, None, x)


def trilha_grid2(compassos=16, nome='grid2'):
    """TRI-06 (edição grid2): batida eletrônica leve em meio-tempo (130 BPM sentido como 65), sub-baixo e pad escuro
    em Lá menor, sem melodia na frente — como a trilha medida na referência do grid2, mas calma e baixa para aula."""
    bpm = 130; bt = 60 / bpm; d = compassos * 4 * bt
    L = np.zeros(int(d * SR) + SR); Rr = np.zeros_like(L)
    prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]  # Am F C G
    for c in range(compassos):
        raiz, ac = prog[(c // 2) % 4]; t0 = c * 4 * bt
        if c % 2 == 0:
            for j, n in enumerate(ac):
                pd = pad(NOTA(n), 8 * bt) * .05; poe(L, pd * (1.1 - j * .15), t0); poe(Rr, pd * (.8 + j * .15), t0)
        for b in (0, 1.5, 2.75):  # sub-baixo sincopado
            sb = baixo(NOTA(raiz - 12), .9 * bt) * .3; poe(L, sb, t0 + b * bt); poe(Rr, sb, t0 + b * bt)
        k = kick() * .34; poe(L, k, t0); poe(Rr, k, t0)
        if c % 2: poe(L, kick() * .2, t0 + 2.5 * bt); poe(Rr, kick() * .2, t0 + 2.5 * bt)
        sn = bandpass(ruido(.22), 700, 4500) * np.exp(-t_(.22) * 16) * .15; poe(L, sn * .9, t0 + 2 * bt); poe(Rr, sn, t0 + 2 * bt)
        for h in range(8):
            g = .16 if h % 2 else .1; x = hat() * g; poe(L, x * .8, t0 + h * bt / 2); poe(Rr, x, t0 + h * bt / 2 + .004)
    x = np.stack([L, Rr], 1)[:int(d * SR)]
    from numpy.fft import rfft, irfft
    for ch in range(2):
        X_ = rfft(x[:, ch]); fr = np.fft.rfftfreq(len(x), 1 / SR); X_ *= 1 / np.sqrt(1 + (fr / 5200) ** 4); x[:, ch] = irfft(X_, len(x))
    f = int(.05 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    save('trilha-' + nome, None, x)


def trilha_abertura(compassos=14, nome='abertura'):
    """TRI-07 abertura de aula (as duas edições): vinheta animada e iluminada para o gancho, no lugar da 'animada'.
    108 BPM em Mi maior (E C#m A B). Compasso 1 = subida (ruído filtrado + pad crescendo), batida de impacto no 2,
    depois groove: bumbo reto, palmas no 2 e 4, chocalho em semicolcheias, baixo em oitavas, acordes curtos de piano
    nos contratempos e arpejo brilhante. Use no gancho (~-14 dB) e no fecho; o resto da aula fica na 'aula' bem baixa."""
    bpm = 108; bt = 60 / bpm; d = compassos * 4 * bt
    L = np.zeros(int(d * SR) + SR); Rr = np.zeros_like(L)
    prog = [(52, [64, 68, 71, 76]), (49, [61, 64, 68, 73]), (45, [61, 64, 69, 73]), (47, [63, 66, 71, 75])]  # E C#m A B
    # compasso 1: subida
    n1 = int(4 * bt * SR); sub = bandpass(ruido(4 * bt), 1200, 9000) * np.linspace(0, 1, n1) ** 2.6 * .2
    poe(L, sub, 0); poe(Rr, sub * .9, 0)
    for a in prog[0][1][:3]:
        pd = pad(NOTA(a), 4 * bt); pd = pd * np.linspace(.02, .16, len(pd)); poe(L, pd, 0); poe(Rr, pd, 0)
    imp = bandpass(ruido(1.6), 3000, 14000) * np.exp(-t_(1.6) * 3.2) * .3  # prato do impacto
    for c in range(1, compassos):
        raiz, ac = prog[(c - 1) % 4]; t0 = c * 4 * bt
        if c == 1 or (c - 1) % 8 == 0: poe(L, imp, t0); poe(Rr, imp * .9, t0); poe(L, kick() * .7, t0); poe(Rr, kick() * .7, t0)
        for a in ac[:3]:
            p_ = pad(NOTA(a), 4 * bt) * .07; poe(L, p_, t0); poe(Rr, p_, t0)
        for b in range(4):
            poe(L, kick() * .55, t0 + b * bt); poe(Rr, kick() * .55, t0 + b * bt)
            if b in (1, 3):
                cl_ = sum(bandpass(ruido(.12), 900, 6000) * np.exp(-t_(.12) * 30) for _ in range(1)) * .3
                for dd in (0, .012, .021): poe(L, cl_ * .8, t0 + b * bt + dd); poe(Rr, cl_, t0 + b * bt + dd + .004)
            for q in range(4):
                h = hat() * (.2 if q % 2 else .11); poe(L, h * .8, t0 + (b + q / 4) * bt); poe(Rr, h, t0 + (b + q / 4) * bt + .003)
            ob = baixo(NOTA(raiz - 12 + (12 if b % 2 else 0)), .45 * bt) * .42
            poe(L, ob, t0 + b * bt + .5 * bt); poe(Rr, ob, t0 + b * bt + .5 * bt)
            for j, n in enumerate(ac[1:]):  # acorde curto de piano no contratempo
                r = rhodes(NOTA(n), .8) * .07 * np.exp(-t_(.8) * 6); poe(L, r * (1.1 - j * .15), t0 + (b + .5) * bt); poe(Rr, r * (.8 + j * .15), t0 + (b + .5) * bt)
        arp = [0, 1, 2, 3, 2, 1, 2, 3]
        if c >= 3:
            for k in range(16):
                n = ac[arp[k % 8]] + 12; pl = pluck(NOTA(n), .3, .3) * .13; pp = .5 * np.sin(k * .8)
                poe(L, pl * (1 - pp), t0 + k * bt / 4); poe(Rr, pl * (1 + pp), t0 + k * bt / 4)
    x = np.stack([L, Rr], 1)[:int(d * SR)]
    from numpy.fft import rfft, irfft
    for ch in range(2):
        X_ = rfft(x[:, ch]); fr = np.fft.rfftfreq(len(x), 1 / SR); X_ *= 1 / np.sqrt(1 + (fr / 9000) ** 4); x[:, ch] = irfft(X_, len(x))
    f = int(.02 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None] ** .7
    save('trilha-' + nome, None, x)


def whoosh_chicote():
    """SFX-12 (grid2): whoosh do chicote horizontal. Pico em 0,15 s (coloque 0,05 s antes do corte), cai em 0,35 s."""
    w = whoosh(.5, 180, 5200, .3); save('whoosh-chicote', None, pan(w, .7, -.7))


def sfx_extras():
    """SFX-13 dinheiro (caixa + moedas, curto e suave), SFX-14 views (tique de contador com brilho), SFX-15 escrever (lápis no papel)."""
    # dinheiro: dois sinos metálicos (ka-ching) + 6 moedinhas
    t = t_(.9); x = np.zeros(len(t))
    for ini, f, g in ((0, 2093, .5), (.07, 2637, .7)):
        n = len(t) - int(ini * SR); tt = t[:n]
        tom = sum(np.sin(2 * np.pi * f * k * tt) / k ** 1.4 for k in (1, 2.76, 5.4)) * np.exp(-tt * 7)
        x[int(ini * SR):] += g * tom
    for i in range(6):
        ini = .12 + i * .055 + rng.uniform(0, .02); f = rng.uniform(3200, 5200); n = int(.12 * SR); tt = t_(.12)
        a = int(ini * SR); x[a:a + n] += .25 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 40)
    save('dinheiro', None, pan(x * env(len(x), .002, .3), -.2, .2))
    # views: tique curto + brilho agudo
    t = t_(.35); x = np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60) * .8 + np.sin(2 * np.pi * 3600 * t) * np.exp(-t * 18) * .25
    save('views', None, x)
    # escrever: rabiscos de ruído filtrado (3 traços)
    x = np.zeros(int(1.2 * SR))
    for ini, d in ((0, .28), (.34, .22), (.62, .4)):
        r = bandpass(ruido(d), 2500, 7000) * env(int(d * SR), .02, .08) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t_(d)))
        a = int(ini * SR); x[a:a + len(r)] += r
    save('escrever', None, x * .6)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    gerar_sfx(); whoosh_chicote(); sfx_extras()
    trilha_aula(); trilha_aula(nome='aula-calma', bateria=False); trilha_grid2(); trilha_abertura()
    for t in ('animada', 'neutra', 'tensao', 'aula', 'aula-calma', 'grid2', 'abertura'):
        if t not in ('aula', 'aula-calma', 'grid2', 'abertura'): trilha(t)
        w = os.path.join(OUT, f'trilha-{t}.wav')  # trilhas ficam em mp3 (menores no repositório)
        os.system(f'ffmpeg -v error -y -i "{w}" -b:a 192k "{w[:-4]}.mp3" && rm "{w}"')
    print('sons gerados em', os.path.abspath(OUT), sorted(os.listdir(OUT)))
