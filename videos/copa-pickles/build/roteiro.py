#!/usr/bin/env python3
"""Roteiro de 'O cachorro que achou a taça da Copa' (roteiros/21-pickles-achou-a-copa.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 57.39
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {13: '', 14: 'Inglaterra,', 19: 'pra', 20: '', 21: 'Copa,', 52: 'pra', 66: 'cerca', 101: 'pra', 102: '', 109: 'Copa.', 121: 'pro', 122: ''}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

D = lambda **k: dict(dict(p='pickles', vis=True, s=.72), **dict(k, x=k.get('x', 0) - .15))   # Pickles: 4 patas, 72% do molde; -0,15 m porque a cabeça fica na frente
H = lambda p, **k: dict(dict(p=p, vis=True), **k)
RUA = .12   # altura da calçada
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
# ---------------- 1: gancho ----------------
plano(0, env='expo', luz='interiorDia', fx=['some'], someT=rel(6, 0) + .05, cena='CEN-82 · C16 lente aberta · FX a taça some (V08)',
      cam=dict(p=[-.6, 1.1, 1.9, -.35, 1.25, .5], l=[0, 1.4, -2.4], fov=56, foco=[2.6, 2.9], ab=1.6))
plano(7, env='rua', luz='dia', fx=['tacaRua'], trans='chicote', cena='CEN-83 · C25 close de lente aberta · E03 · rabo abanando (V06) · FX brilho',
      acoes=[D(x=.95, z=-2.15, y=RUA, exp='feliz')],
      cam=dict(p=[1.35, .7, -.55, 1.3, .66, -.85], l=[1.25, .5, -2.3], fov=62))
# ---------------- 2: o roubo ----------------
plano(13, env='rua', luz='dia', fx=['limpa'], cena='CEN-83 · C20 drone · Londres, 1966',
      cam=dict(p=[-5, 7, 7, -2.5, 5, 5], l=[0, 1, -5, 0, 1, -4]))
plano(16, env='expo', luz='interiorDia', fx=['limpa'], cena='CEN-82 · C19 grua em arco · E01 · guarda ao lado da vitrine',
      acoes=[H('guarda', x=1.45, z=-2.1, exp='neutro', pose='cintura')],
      cam=dict(p=[0, 1.7, 2.4, 0, 1.6, 2.2], l=[.2, 1.2, -2.3], arc=[-16, 10], fov=52))
plano(22, env='expo', luz='interiorDia', fx=['limpa'], cena='CEN-82 · C07 close · a taça na vitrine (holofote)',
      cam=dict(p=[.25, 1.62, -.55, .12, 1.55, -1.05], l=[0, 1.48, -2.4], fov=44, foco=[1.6, 1.4], ab=1.4))
plano(30, env='expoNoite', luz='noite', fx=['some'], someT=rel(33, 30), trans='fusao', cena='CEN-82 noite · C05 travelling (V17) · FX a taça some (V08)',
      cam=dict(p=[-1.7, 1.45, .9, -.5, 1.45, .9], l=[-.6, 1.25, -2.4, .1, 1.25, -2.4], fov=50))
plano(34, env='ruaNoite', luz='noite', fx=['lanternas'], cena='CEN-83 noite · C20 drone · M02 correndo (V06) · E05 · FX lanternas',
      acoes=[H('guarda', x=-2.6, z=-1.1, y=RUA, exp='preocupado', walk=True, vx=1.1), H('guarda2', x=-3.8, z=-.5, y=RUA, exp='desconfiado', walk=True, vx=1.1)],
      cam=dict(p=[-5, 4.6, 4.2, -3, 3.6, 3.4], l=[-1.5, .8, -1.3, -.5, .8, -1.3]))
plano(41, env='ruaNoite', luz='noite', fx=['bilhete'], cena='CEN-83 noite · C17 primeiro plano desfocado · E04 · FX bilhete de recortes (V05)',
      acoes=[H('guarda', x=0, z=-1.4, y=RUA, exp='choque')],
      cam=dict(p=[.5, 1.55, 1.3, .4, 1.55, 1.0], l=[0, 1.5, -1.4], fov=50))
plano(43, env='ruaNoite', luz='noite', fx=['lanternas'], cena='CEN-83 noite · C07 close · E16 · M encolhido (V10)',
      acoes=[H('guarda', x=0, z=-1.4, y=RUA, exp='espanto', pose='encolhido')],
      cam=dict(p=[.12, 1.78, .5, .08, 1.74, .15], l=[0, 1.66, -1.4], fov=48))
# ---------------- 3: o passeio ----------------
plano(46, env='rua', luz='dia', fx=['limpa'], trans='flash', cena='CEN-83 · C05 travelling lateral (V17) · M02 caminhada (V06) · E03',
      acoes=[H('david', x=-3.3, z=-1.35, y=RUA, exp='feliz', walk=True, vx=.6), D(x=-2.2, z=-1.0, y=RUA, exp='feliz', walk=True, vx=.6)],
      cam=dict(p=[-3.0, 1.2, 2.7, -1.6, 1.2, 2.7], l=[-2.6, .95, -1.3, -1.2, .95, -1.3], fov=50))
plano(49, env='rua', luz='dia', fx=['limpa'], cena='CEN-83 · C19 grua em arco · M02 (V06) · E03',
      acoes=[H('david', x=-1.6, z=-1.35, y=RUA, exp='feliz', walk=True, vx=.5), D(x=-.5, z=-1.0, y=RUA, exp='feliz', walk=True, vx=.5)],
      cam=dict(p=[-.6, 1.6, 3.4, -.6, 1.6, 3.4], l=[-.4, .9, -1.2], arc=[12, -10], fov=52))
plano(58, env='rua', luz='dia', fx=['limpa'], cena='CEN-83 · C25 close de lente aberta · E03 (Pickles)',
      acoes=[D(x=-.4, z=-1.0, y=RUA, exp='feliz', walk=True, vx=.25)],
      cam=dict(p=[.55, .72, .35, .6, .7, .1], l=[.05, .55, -1.0], fov=62))
# ---------------- 4: a cerca viva ----------------
plano(60, env='rua', luz='dia', fx=['cheiro'], cena='CEN-83 · C16 lente aberta · M farejar (V06) · FX cheiro (V05)',
      acoes=[D(x=.95, z=-2.05, y=RUA, exp='desconfiado', fareja=True), H('david', x=-.5, z=-1.45, y=RUA, exp='neutro', look=1)],
      cam=dict(p=[2.7, .62, -.45, 2.45, .6, -.7], l=[1.0, .45, -2.15], fov=60, foco=[1.8, 2.4], ab=1.5))
plano(68, env='rua', luz='dia', fx=['cheiro'], cena='CEN-83 · C11 chegada (V04) · M puxar (V09) · E08 David · E15 Pickles',
      acoes=[D(x=.95, z=-2.05, y=RUA, exp='determinado', fareja=True), H('david', x=-.25, z=-1.45, y=RUA, exp='esforco', pose='puxando', look=1)],
      cam=dict(p=[.45, 1.3, 2.4, .35, 1.25, 1.9], l=[.35, .8, -1.8], fov=52))
plano(73, env='rua', luz='dia', fx=['pacote'], cena='CEN-83 · C25 close de lente aberta · embrulho de jornal debaixo das folhas (V07)',
      acoes=[D(x=.85, z=-2.05, y=RUA, exp='desconfiado', fareja=True)],
      cam=dict(p=[2.35, .62, -1.15, 2.2, .55, -1.45], l=[1.6, .22, -2.42], fov=50))
plano(81, env='rua', luz='dia', fx=['pacote'], cena='CEN-83 · C07 close · E04 · olhar V07 para o embrulho',
      acoes=[D(x=.1, z=-1.65, y=RUA, exp='feliz'), H('david', x=2.3, z=-2.0, y=RUA, exp='choque', look=-1)],
      cam=dict(p=[2.05, 1.55, .3, 2.0, 1.5, .0], l=[1.9, 1.05, -2.2], fov=50))
plano(84, env='rua', luz='dia', fx=['abre'], abreT=rel(86, 84), cena='CEN-83 · C22 vertigem · E16 · FX brilho dourado e raios (V11)',
      acoes=[D(x=.1, z=-1.65, y=RUA, exp='feliz'), H('david', x=2.3, z=-2.0, y=RUA, exp='espanto', look=-1)],
      cam=dict(p=[1.85, 1.15, 1.6, 1.8, 1.05, -.4], l=[1.7, .7, -2.3], fov=[28, 58]))
# ---------------- 5: herói nacional ----------------
plano(88, env='rua', luz='dia', fx=['jornal'], trans='chicote', cena='CEN-83 · C02 push-in · E03 · FX jornais girando (V05)',
      acoes=[D(x=0, z=-1.6, y=RUA, exp='feliz')],
      cam=dict(p=[.35, .95, 1.5, .25, .9, .7], l=[.15, .6, -1.6], fov=52))
plano(93, env='rua', luz='dia', fx=['flashes'], cena='CEN-83 · C24 por cima do ombro · E03 · FX flashes de câmera',
      acoes=[H('jorn', x=-1.35, z=-.85, y=RUA, exp='espanto', pose='mostrando', prop='camera'), D(x=.6, z=-1.9, y=RUA, exp='feliz', inclina=True)],
      cam=dict(p=[-1.95, 1.5, .45, -1.75, 1.45, .25], l=[.6, .7, -1.9], fov=52))
plano(95, env='estudio', luz='interior', fx=['gravata'], trans='flash', cena='CEN-97 estúdio de TV · C19 grua em arco · E03 · Pickles de gravata-borboleta',
      acoes=[D(x=.15, z=-2.25, y=.8, exp='feliz', gravata=True), H('jorn', x=-.95, z=-2.0, exp='feliz', pose='mostrando', prop='microfone')],
      cam=dict(p=[0, 1.45, 1.4, 0, 1.45, 1.4], l=[-.2, 1.1, -2.2], arc=[-14, 10], fov=50))
plano(98, env='banquete', luz='interior', fx=['confete'], cena='CEN-98 banquete · C03 recuo (V03) · E03 · Pickles na cadeira',
      acoes=[D(x=-.85, z=-2.95, y=.55, exp='feliz', gravata=True), H('jog1', x=.3, z=-2.95, exp='feliz', pose='acenando'), H('jog2', x=1.25, z=-2.95, exp='feliz', pose='comemora')],
      cam=dict(p=[0, 1.45, .8, 0, 1.65, 2.3], l=[-.3, 1.1, -2.5], fov=52))
plano(106, env='banquete', luz='interior', fx=['ergue'], ergueT=rel(107, 106), cena='CEN-98 · C21 grua (V04) · M erguer a taça (V04) · E03 · FX confete',
      acoes=[H('jog1', x=0, z=-2.95, exp='feliz', pose='erguendo'), D(x=-1.0, z=-2.95, y=.55, exp='feliz', gravata=True), H('jog2', x=1.0, z=-2.95, exp='feliz', pose='comemora')],
      cam=dict(p=[.1, 1.0, .9, .1, 1.9, 1.3], l=[0, 1.5, -2.6], fov=54))
# ---------------- 6: o destino da taça ----------------
plano(110, env='mapa', luz='dia', fx=['voa'], voaT=99, triT=99, trans='flash', cena='CEN-99 mapa-mesa · C23 vista de cima · a taça na Inglaterra',
      cam=dict(p=[.6, 4.4, .2, .3, 3.7, -.3], l=[-.3, 0, -2.4], fov=50))
plano(115, env='mapa', luz='dia', fx=['voa'], voaT=rel(117, 115), triT=99, cena='CEN-99 · C20 drone · FX a taça atravessa o mar (V05) e deixa o rastro',
      cam=dict(p=[-.8, 5.6, 2.6, -1.4, 4.8, 2.8], l=[-1.0, 0, -1.2, -1.8, 0, -.3], fov=52))
plano(121, env='mapa', luz='dia', fx=['tri'], triT=rel(126, 121) - .1, cena='CEN-99 · C07 close · FX 3 estrelas do tri (V11)',
      cam=dict(p=[-2.3, 2.0, 2.4, -2.35, 1.8, 2.1], l=[-2.4, .7, .6], fov=50))
plano(127, env='rio', luz='noite', fx=['rioTaca'], trans='fusao', cena='CEN-84 sede no Rio · C16 lente aberta · a taça na vitrine',
      cam=dict(p=[-.7, 1.05, .7, -.45, 1.2, .05], l=[0, 1.35, -2.3], fov=58, foco=[2.3, 2.6], ab=1.5))
plano(129, env='rio', luz='noite', fx=['roubo'], trans='flash', cena='CEN-84 · C02 push-in · vitrine vazia, cacos, alarme e lanterna',
      cam=dict(p=[.35, 1.6, 1.5, .2, 1.5, .6], l=[0, 1.0, -2.3], fov=52))
plano(133, env='rio', luz='noite', fx=['roubo'], cena='CEN-84 · C03 recuo (V03) · a noite do Rio pela janela',
      cam=dict(p=[0, 1.5, -.9, .05, 1.6, 1.4], l=[0, 1.4, -6], fov=54))
# ---------------- tempos e legendas ----------------
ini = [0.0 if p['w0'] == 0 else round(WD[p['w0']]['s'] - .04, 3) for p in P]
fins = ini[1:] + [FIM]
ROT = []
for k, p in enumerate(P):
    t0, t1 = ini[k], fins[k]
    w1 = P[k + 1]['w0'] if k + 1 < len(P) else len(WD)
    # legenda: blocos de 1 a 3 palavras (≤13 letras), na hora da fala (08-edicao C)
    cap, blk, bs = [], [], None
    for i in range(p['w0'], w1):
        txt = palavra(i)
        if not txt: continue
        if blk and (len(blk) == 3 or len(' '.join(blk + [txt])) > 13 or blk[-1][-1] in ',.:?'):
            cap.append([round(max(0, bs - t0), 3), ' '.join(blk)]); blk = []
        if not blk: bs = WD[i]['s']
        blk.append(txt)
    if blk: cap.append([round(max(0, bs - t0), 3), ' '.join(blk)])
    # curva de câmera pela tabela da biblioteca (09-curvas-de-movimento: "Onde usar")
    cc = next((c for c in p['cena'].replace('·', ' ').split() if c in CAMV), None)
    if cc: p['cam'] = dict(p['cam'], c=CAMV[cc])
    p['cena'] = p['cena'] + ' · ' + p['cam']['c'] + (' · grupo ' + p.get('gc', 'V05') if p.get('gm') else '')
    s = {k2: v for k2, v in p.items() if k2 not in ('w0',)}
    s['dur'] = round(t1 - t0, 3); s['t0'] = t0; s['cap'] = cap
    s.setdefault('acoes', [])
    for a in s['acoes']:
        if 'kw' in a: a['t'] = round(max(.01, WD[a.pop('kw')]['s'] - t0 - .02), 3)
    ROT.append(s)
(AQUI / 'roteiro.json').write_text(json.dumps(ROT, ensure_ascii=False, indent=0))
print(len(ROT), 'planos; menor', min(r['dur'] for r in ROT), 'maior', max(r['dur'] for r in ROT))
for i, r in enumerate(ROT):
    print(f"{i:2d} {r['t0']:6.2f} {r['dur']:.2f} {r['env']:11s} {' | '.join(c[1] for c in r['cap'])}")
