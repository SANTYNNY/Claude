#!/usr/bin/env python3
"""Roteiro de 'Por que a tampa do bueiro é redonda' (roteiros/37-bueiro-redondo.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 38.92
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {0: 'Por que', 6: 'bueiro', 21: 'pessoa.', 60: 'pra', 77: 'pra', 88: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def beto(**k): return H('beto', **dict(dict(x=.95, z=-1.45, exp='neutro'), **k))
plano(0, env='ruaB', luz='dia', fx=['limpa'], cena='CEN-127 · C23 vista de cima (V02) · a tampa redonda no meio da rua',
      cam=dict(p=[0, 4.2, -.2, 0, 3.2, -.6], l=[0, 0, -1.5], fov=44))
plano(9, env='ruaB', luz='dia', fx=['limpa'], cena='CEN-127 · C16 lente aberta · Beto aponta a tampa · E18',
      acoes=[beto(exp='desconfiado', pose='apontando', look=-1)], cam=dict(p=[-.9, .45, 1.2, -.6, .5, .9], l=[.1, .6, -1.5], fov=60))
plano(14, env='ruaB', luz='dia', fx=['ergue'], cena='CEN-127 · C07 · Beto tenta erguer a tampa, pesada · E06 esforço · V09',
      acoes=[beto(x=.7, z=-1.3, exp='raiva', pose='puxando', look=-1)], cam=dict(p=[1.6, 1.0, .9, 1.3, .95, .6], l=[.3, .6, -1.5], fov=50), tremor=[.9, .6])
plano(18, env='ruaB', luz='dia', fx=['ergue'], cena='CEN-127 · C25 close · o rosto do Beto no esforço · E06',
      acoes=[beto(x=.7, z=-1.3, exp='raiva', pose='puxando', look=-1)], cam=dict(p=[1.6, 1.8, .5, 1.5, 1.76, .2], l=[.7, 1.6, -1.3], fov=46), tremor=[0, .8])
plano(22, env='corteB', luz='dia', fx=['paira'], trans='flash', cena='CEN-128 bueiro em corte · C04 descendo (V05) · o colega trabalha lá embaixo · E05',
      acoes=[H('colega', x=0, y=-3.85, z=-1.5, s=.8, exp='preocupado', look=1)], cam=dict(p=[0, .9, 3.4, 0, -1.7, 3.6], l=[0, .3, -1.5, 0, -2.8, -1.5], fov=50))
plano(27, env='corteB', luz='dia', fx=['paira'], cena='CEN-128 · C25 close · o colega olha para cima, preocupado · E05',
      acoes=[H('colega', x=0, y=-3.85, z=-1.5, s=.8, exp='preocupado', look=1)], cam=dict(p=[.25, -2.75, -.2, .2, -2.8, -.45], l=[0, -2.95, -1.5], fov=46))
plano(34, env='corteB', luz='dia', fx=['quadra'], cena='CEN-128 · C02 push-in · aparece a tampa quadrada (V11)',
      cam=dict(p=[0, 1.6, 3.4, 0, 1.4, 2.6], l=[0, .7, -1.5], fov=44))
plano(39, env='corteB', luz='dia', fx=['diagonal'], cena='CEN-128 · C19 grua em arco · a quadrada vira na diagonal; a régua mostra a diagonal maior (V10)',
      cam=dict(p=[0, 1.4, 3.0, 0, 1.4, 3.0], l=[0, .8, -1.5], arc=[-18, 12], fov=44))
plano(45, env='corteB', luz='dia', fx=['despenca'], caiT=rel(50, 45), cena='CEN-128 · C04 · ela passa pelo buraco e despenca (queda livre) · E04',
      acoes=[H('colega', x=.25, y=-3.85, z=-1.3, s=.8, exp='neutro', look=1), dict(p='colega', exp='choque', kw=51)],
      cam=dict(p=[.2, .9, 3.6, .2, -1.5, 3.8], l=[0, .5, -1.5, 0, -2.8, -1.5], fov=52), tremor=[2.2, .5])
plano(52, env='corteB', luz='dia', fx=['redonda'], cena='CEN-128 · C07 · a redonda aparece (V11)',
      cam=dict(p=[-.6, 1.5, 2.8, -.4, 1.4, 2.4], l=[0, 1.0, -1.5], fov=44))
plano(55, env='corteB', luz='dia', fx=['gira'], cena='CEN-128 · C19 grua em arco · a redonda gira: a mesma largura por todo lado',
      cam=dict(p=[0, 1.6, 2.6, 0, 1.6, 2.6], l=[0, 1.0, -1.5], arc=[16, -16], fov=44))
plano(63, env='corteB', luz='dia', fx=['naoCabe'], cena='CEN-128 · C02 push-in · ela desce e fica presa na borda (V04)',
      cam=dict(p=[1.4, 1.0, 2.4, 1.0, .9, 1.6], l=[0, .55, -1.5], fov=44))
plano(73, env='ruaB', luz='dia', fx=['rola'], rx=[-2.4, .2], cena='CEN-127 · C05 travelling (V17) · Beto rola a tampa como roda (M02) · E03',
      acoes=[beto(x=-3.0, z=-.6, exp='feliz', walk=True, vx=1.0)], cam=dict(p=[-1.6, .9, 2.4, 1.2, .9, 2.4], l=[-1.6, .6, -1.0, 1.2, .6, -1.0], fov=52))
plano(79, env='ruaB', luz='dia', fx=['rola'], rx=[.2, 2.6], cena='CEN-127 · C16 lente aberta de frente · a tampa vem rolando na direção da câmera',
      acoes=[beto(x=-.6, z=-.6, exp='feliz', walk=True, vx=1.0)], cam=dict(p=[3.6, .45, .2, 3.3, .5, -.2], l=[1.0, .5, -1.0], fov=56))
plano(87, env='ruaB', luz='dia', fx=['giraEncaixe'], cena='CEN-127 · C16 lente aberta · a tampa gira no ar sobre o buraco',
      acoes=[beto(x=1.1, z=-1.9, exp='neutro', look=-1)], cam=dict(p=[-.7, .35, .4, -.5, .4, .2], l=[0, .5, -1.5], fov=58))
plano(90, env='ruaB', luz='dia', fx=['giraEncaixe'], cena='CEN-127 · C23 vista de cima · a tampa gira em qualquer posição',
      cam=dict(p=[0, 3.2, -1.2, 0, 2.6, -1.3], l=[0, .4, -1.5], fov=44, roll=[0, 25]))
plano(97, env='ruaB', luz='dia', fx=['encaixa'], cena='CEN-127 · C07 · caiu e encaixou (V08) + poeira · E03', tremor=[.4, .4],
      acoes=[beto(x=1.1, z=-1.9, exp='feliz', pose='comemora', look=-1)], cam=dict(p=[.9, 1.1, 1.2, .75, 1.0, .9], l=[0, .1, -1.5], fov=50))
plano(100, env='ruaB', luz='dia', fx=['limpa'], cena='CEN-127 · C20 drone subindo (V05) · a rua toda, a tampa no meio · E03',
      acoes=[beto(x=.9, z=-1.4, exp='feliz', pose='acenando')], cam=dict(p=[0, 1.4, 1.6, 0, 6.0, 2.2], l=[0, .5, -1.5, 0, 0, -2.5], fov=50))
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
