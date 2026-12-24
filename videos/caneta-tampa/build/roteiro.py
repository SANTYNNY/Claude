#!/usr/bin/env python3
"""Roteiro de 'O furinho na tampa da caneta' (roteiros/41-furinho-na-tampa-da-caneta.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 36.91
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {13: 'pra', 20: 'pra', 68: 'pra', 75: '', 96: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
TEO = dict(x=0, y=-.35, z=-1.95, s=.85)
def teo(**k): return H('teo', **dict(TEO, **k))
KIDS = [H('kid1', x=-1.8, y=-.35, z=-1.95, s=.85, exp='neutro'), H('kid2', x=1.8, y=-.35, z=-3.55, s=.85, exp='neutro')]
def kids(**e): return [dict(a, **e) for a in KIDS]
PEN = dict(p=[.62, .93, -1.2, .5, .9, -1.27], l=[.244, .8, -1.39], fov=40)
plano(0, env='sala', luz='interiorDia', fx=['furoCan'], cena='CEN-137 · C25 close de lente aberta · C02 push-in (V02) · o furinho da tampa brilha',
      acoes=[teo(exp='neutro')], cam=PEN)
plano(9, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C07 · Téo segura a caneta, desconfiado · E18',
      acoes=[teo(exp='desconfiado', pose='segurando')] + kids(), cam=dict(p=[.3, 1.25, .2, .2, 1.2, -.1], l=[0, 1.0, -1.95], fov=50))
plano(17, env='tampas', luz='noite', fx=['heroi'], trans='flash', cena='CEN-144 · C19 grua em arco · a tampa gira e o furo acende (V11)',
      cam=dict(p=[0, 1.1, 1.6, 0, 1.1, 1.6], l=[0, .7, -1.5], arc=[-16, 14], fov=44))
plano(24, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C05 travelling (V17) · a turma; Téo com a tampa na boca · E09',
      acoes=[teo(exp='tedio', pose='segurando')] + kids(exp='tedio') + [H('prof', x=2.6, z=-5.0, exp='feliz', pose='apontando')],
      cam=dict(p=[-1.6, 1.6, 1.4, -.6, 1.6, 1.2], l=[-.6, 1.0, -3, .2, 1.0, -3], fov=54))
plano(34, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C25 close · Téo mordendo a tampa · E09',
      acoes=[teo(exp='tedio', pose='segurando')], cam=dict(p=[.45, 1.18, -.9, .4, 1.16, -1.1], l=[.15, 1.05, -1.95], fov=46))
plano(36, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C21 holandesa · a tampa escorrega · E04',
      acoes=[teo(exp='tedio', pose='segurando'), dict(p='teo', exp='choque', pose='parado', kw=41)],
      cam=dict(p=[-.3, 1.2, -.6, -.35, 1.2, -.85], l=[0, 1.05, -1.95], fov=48, roll=[0, -7]))
plano(42, env='garganta', luz='interiorDia', fx=['cai'], cena='CEN-138 · C04 descendo (V05) · a tampa cai pelo tubo (V08)',
      cam=dict(p=[.2, 3.0, 2.2, .1, 1.5, 1.8], l=[0, 2.8, -1.5, 0, 1.1, -1.5], fov=46))
plano(47, env='garganta', luz='interiorDia', fx=['trava'], cena='CEN-138 · C02 push-in · sem furo, o ar para embaixo da tampa',
      cam=dict(p=[.8, 2.2, 1.6, .6, 2.0, 1.1], l=[0, .9, -1.5], fov=46))
plano(57, env='garganta', luz='interiorDia', fx=['passa'], cena='CEN-138 · C17 · com furo, o ar passa em fila (V05)',
      cam=dict(p=[-1.0, 1.3, 2.0, -.7, 1.2, 1.6], l=[0, 1.1, -1.5], fov=46))
plano(66, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C07 · Téo respira com a mão no peito · E05',
      acoes=[teo(exp='preocupado')] + kids(exp='choque', look=1), cam=dict(p=[.2, 1.3, .6, .15, 1.25, .2], l=[0, 1.0, -1.95], fov=50))
plano(70, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C05 · a professora chega correndo (M02, V05) · E15 → E13',
      acoes=[teo(exp='preocupado'), H('prof', x=2.6, z=-1.6, exp='determinado', walk=True, vx=-.95), dict(p='prof', walk=False, kw=74), dict(p='teo', exp='alivio', kw=74)],
      cam=dict(p=[1.4, 1.5, .9, .9, 1.45, .6], l=[1.0, 1.0, -1.9, .4, 1.0, -1.9], fov=52))
plano(77, env='tampas', luz='noite', fx=['todas'], cena='CEN-144 · C19 grua em arco · tampas de todas as cores, todas com furinho',
      cam=dict(p=[0, 1.4, 2.3, 0, 1.4, 2.3], l=[0, .9, -1.7], arc=[14, -16], fov=48))
plano(87, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C25 close · o furinho do lado da caneta',
      cam=dict(p=[-.05, .9, -.92, -.08, .88, -1.0], l=[-.114, .8, -1.22], fov=40))
plano(94, env='sala', luz='interiorDia', fx=['tinta'], cena='CEN-137 · C02 push-in · a tinta descendo pela carga (V05)',
      cam=dict(p=[.05, .95, -.95, 0, .92, -1.05], l=[-.05, .8, -1.32], fov=42))
plano(101, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C05 travelling · a turma escrevendo, ninguém repara',
      acoes=[teo(exp='feliz', pose='segurando')] + kids(exp='feliz') + [H('prof', x=2.6, z=-5.0, exp='feliz')],
      cam=dict(p=[1.8, 1.5, 1.2, .8, 1.5, 1.0], l=[.8, 1.0, -3, -.2, 1.0, -3], fov=54))
plano(106, env='sala', luz='interiorDia', fx=['limpa'], cena='CEN-137 · C03 recuo (V03) · Téo, a professora e a turma sorrindo · E03',
      acoes=[teo(exp='feliz'), H('prof', x=.85, z=-1.8, exp='feliz', pose='acenando')] + kids(exp='feliz'),
      cam=dict(p=[.2, 1.3, -.3, .3, 1.7, 1.6], l=[.2, 1.0, -2.2], fov=52))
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
