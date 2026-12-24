"""Mixa narração + trilha + efeitos do roteiro, no padrão medido na referência (cerebro-aula/4-som.md).
uso: python3 mixar.py <roteiro.js> <saida.wav>

Lê do roteiro (window.ROTEIRO):
  audio:   caminho da narração (relativo a cerebro-aula/, como as imagens)
  som: {
    trilhas: [{t, nome:'animada'|'neutra'|'tensao' | arquivo:'...mp3', db:-17}],  # troca de trilha em cada "próximo passo"
    cortes:  [{t, dur}],          # trilha some (corte seco) — o "drop" antes de uma frase forte
    sfx:     [{t, nome, db}],     # efeitos extras (whoosh, riser, impacto, clique, pop, digitar, ding, brilho, contador, erro)
    auto:    true                 # efeitos automáticos pelas transições (padrão: true)
  }
Níveis: trilha ≈ 17 dB abaixo da voz (medido: voz -17,8 dBFS, trilha -34 dBFS); final normalizado a -14 LUFS.
"""
import json, os, subprocess, sys
import numpy as np

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
SONS = os.path.join(AQUI, '..', 'sons')


def ler_roteiro(caminho):
    js = f"global.window={{}};require({json.dumps(os.path.abspath(caminho))});console.log(JSON.stringify(window.ROTEIRO))"
    return json.loads(subprocess.check_output(['node', '-e', js]))


def decodificar(arq):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', arq, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def som(nome):
    for ext in ('.wav', '.mp3'):
        p = os.path.join(SONS, nome + ext)
        if os.path.exists(p):
            return decodificar(p)
    raise FileNotFoundError(nome)


def colar(buf, x, t, db=0.0):
    i = int(round(t * SR))
    if i < 0:
        x = x[-i:]; i = 0
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[:j - i] * 10 ** (db / 20)


def main(rot, saida):
    R = ler_roteiro(rot)
    base = os.path.join(AQUI, R.get('base', '../'))
    voz = decodificar(os.path.join(base, R['audio'])) if R.get('audio') else np.zeros((int(R.get('duracao', 10) * SR), 2))
    dur = max(len(voz) / SR, R.get('duracao', 0))
    N = int(dur * SR) + SR
    mix_voz = np.zeros((N, 2)); mix_voz[:len(voz)] = voz
    # nível de referência da voz (só trechos com fala)
    blocos = voz[:len(voz) // 4410 * 4410].reshape(-1, 4410, 2)
    nv = np.array([rms_db(b) for b in blocos]) if len(blocos) else np.array([-20.0])
    fala = nv[(nv > np.percentile(nv, 30)) & (nv > -60)]
    voz_db = float(np.median(fala)) if len(fala) > 3 else -20.0  # sem narração: usa -20 dBFS como referência
    S = R.get('som', {})

    # ---- trilha ----
    trilhas = sorted(S.get('trilhas', [{'t': 0, 'nome': 'neutra'}]), key=lambda o: o['t'])
    bed = np.zeros((N, 2)); xf = int(.35 * SR)
    for k, tr in enumerate(trilhas):
        if tr.get('nome') == 'silencio':
            continue
        x = decodificar(os.path.join(base, tr['arquivo'])) if tr.get('arquivo') else som('trilha-' + tr.get('nome', 'neutra'))
        ini = int(tr['t'] * SR); fim = int(trilhas[k + 1]['t'] * SR) if k + 1 < len(trilhas) else N
        # tr['xf'] (s): duração da troca que ENTRA nesta trilha (a anterior se estende e some nesse tempo)
        xi = int(tr.get('xf', .35) * SR); xo = int(trilhas[k + 1].get('xf', .35) * SR) if k + 1 < len(trilhas) else xf
        n = fim - ini + xo
        rep = np.tile(x, (n // len(x) + 1, 1))[:n]
        alvo = voz_db + tr.get('db', -17.0)
        rep = rep * 10 ** ((alvo - rms_db(x)) / 20)
        e = np.ones(n); e[:xi] = np.linspace(0, 1, xi) if k else 1; e[-xo:] = np.linspace(1, 0, xo)
        colar(bed, rep * e[:, None], tr['t'])
    for c in S.get('cortes', []):  # corte seco da trilha (fade de 40 ms) e volta em 0,25 s
        a = int(c['t'] * SR); b = int((c['t'] + c.get('dur', 1.0)) * SR); f = int(.04 * SR); v = int(.25 * SR)
        g = np.ones(N); g[a:b] = 0; g[max(0, a - f):a] = np.linspace(1, 0, min(f, a)); g[b:b + v] = np.linspace(0, 1, len(g[b:b + v]))
        bed *= g[:, None]

    # ---- efeitos ----
    fx = np.zeros((N, 2)); lista = list(S.get('sfx', []))
    if S.get('auto', True):
        # referência: efeito audível em só ~3 % das trocas, nas viradas de bloco (orbe/feixe).
        # whoosh em subir/lado e impacto em 'palavra' só quando a cena pede (sfx:'whoosh' / sfx:'impacto')
        AUTO = {'orbe': ('impacto', .05, -12), 'feixe': ('brilho', .0, -18),
                'chicote': ('whoosh-chicote', .05, -11)}  # grid2: whoosh em cada chicote (pico no meio do giro, ~11 dB abaixo da voz)
        for c in R.get('cenas', []):
            if c.get('sfx') is False:
                continue
            if isinstance(c.get('sfx'), str):
                lista.append({'t': c['t'], 'nome': c['sfx'], 'db': c.get('sfxDb', -14)}); continue
            a = AUTO.get(c.get('ent'))
            if a and c['t'] > 0:
                lista.append({'t': c['t'] + a[1], 'nome': a[0], 'db': a[2]})
            # cenas L23–L28 e efeitos FX: som de dinheiro, views, lápis, marcação e cliques, sem exagero
            t0 = c['t']; em = c.get('em') if isinstance(c.get('em'), list) else []
            for f in c.get('fx', []):
                nome = {'dinheiro': ('dinheiro', -17), 'views': ('views', -21)}.get(f.get('tipo'))
                if nome: lista.append({'t': t0 + f['t'], 'nome': nome[0], 'db': nome[1]})
            # certo/errado: selo verde toca 'ding' e selo vermelho toca 'erro' (baixinho), quando o selo aparece
            if c.get('tipo') in ('icones', 'estilos', 'cartoes') and S.get('selosSom', True):
                its = c.get('itens') or []
                for i, o in enumerate(its):
                    sel = (o.get('selo') if isinstance(o, dict) else None) or ((c.get('selos') or [None]*99)[i] if i < len(c.get('selos') or []) else None)
                    if not sel: continue
                    if c.get('tipo') == 'estilos': ts = (c.get('emSelos') or [])[i] if i < len(c.get('emSelos') or []) else (em[i] + .6 if i < len(em) else .6)
                    else: ts = (o.get('emSelo') if isinstance(o, dict) and o.get('emSelo') is not None else (em[i] if i < len(em) else .1 + i * .14) + .6)
                    lista.append({'t': t0 + ts, 'nome': 'ding' if sel == 'ok' else 'erro', 'db': -21 if sel == 'ok' else -20})
            if c.get('tipo') == 'arrastar':
                for x in em: lista.append({'t': t0 + x + .75, 'nome': 'pop', 'db': -20})
            if c.get('tipo') == 'yttransc' and c.get('emAbrir') is not None:
                lista.append({'t': t0 + c['emAbrir'], 'nome': 'clique', 'db': -18})
            if c.get('tipo') == 'caderno':
                for x in em: lista.append({'t': t0 + x, 'nome': 'escrever', 'db': -24})
            if c.get('tipo') == 'calendario':
                for m in c.get('marcas', []): lista.append({'t': t0 + m['t'], 'nome': 'pop', 'db': -22})
            for campo in ('emClique', 'emEscolha', 'emMais'):
                if c.get(campo) is not None: lista.append({'t': t0 + c[campo], 'nome': 'clique', 'db': -18})
            if c.get('tipo') == 'ytvideo' and c.get('emRolar') is not None and c.get('emMais') is None:
                lista.append({'t': t0 + c['emRolar'] + 1, 'nome': 'clique', 'db': -18})
            if c.get('tipo') == 'ytstudio' and (c.get('botao') or {}).get('t') is not None:
                lista.append({'t': t0 + c['botao']['t'], 'nome': 'clique', 'db': -18})
        for k in R.get('cursor', []):
            if k.get('clique'):
                lista.append({'t': k['t'], 'nome': 'clique', 'db': -16})
    cache = {}
    for e in lista:
        if e['nome'] not in cache:
            cache[e['nome']] = som(e['nome'])
        x = cache[e['nome']]
        colar(fx, x * 10 ** ((voz_db - rms_db(x[np.abs(x).max(1) > 1e-3]) if len(x) else 0) / 20), e['t'], e.get('db', -14))

    mix = mix_voz + bed + fx
    tmp = saida + '.tmp.wav'
    import wave
    with wave.open(tmp, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix[:int(dur * SR)] / max(1, np.abs(mix).max() / .95), -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11', '-ar', str(SR), saida])
    os.remove(tmp)
    print(f'mix pronto: {saida}  ({dur:.1f} s, voz {voz_db:.1f} dBFS, {len(lista)} efeitos, {len(trilhas)} trechos de trilha)')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
