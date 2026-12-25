#!/usr/bin/env python3
"""Roteiro de 'As bolinhas pretas no vidro do carro' (roteiros/35-bolinhas-pretas-no-vidro-do-carro.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 38.19
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {15: 'enfeite.', 17: 'para-brisa', 97: 'pro'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def duda(**k): return H('duda', **dict(dict(x=.75, z=-.6, exp='neutro'), **k))
WS = [-1.3, 1.25, -.55]   # centro do para-brisa
plano(0, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C25 close de lente aberta (V07) · as bolinhas na borda do vidro',
      cam=dict(p=[-.2, 1.55, .35, -.35, 1.5, .2], l=[-1.0, 1.0, -.75], fov=40))
plano(5, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C17 · a borda preta do vidro, do outro lado do carro',
      cam=dict(p=[-2.5, 1.35, .6, -2.35, 1.32, .4], l=[-1.95, 1.0, -.62], fov=40))
plano(11, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C07 · Duda olha o vidro, desconfiada · E18 · V10',
      acoes=[duda(exp='desconfiado', pose='apontando', look=-1)], cam=dict(p=[1.9, 1.4, 2.6, 1.6, 1.35, 2.2], l=[-.2, 1.0, -1.0], fov=50))
plano(16, env='corteV', luz='interiorDia', fx=['semBolas'], trans='flash', cena='CEN-125 para-brisa em corte · C19 grua em arco · o vidro na moldura',
      cam=dict(p=[0, 1.4, 3.2, 0, 1.4, 3.2], l=[0, 1.2, -1.5], arc=[-20, 8], fov=58))
plano(21, env='corteV', luz='interiorDia', fx=['sobe'], cena='CEN-125 · C04 · o vidro sobe e mostra o cordão de cola (V11)',
      cam=dict(p=[2.0, 2.2, 3.0, 1.6, 2.0, 2.6], l=[0, 1.4, -1.5], fov=58))
plano(24, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C16 lente aberta de baixo · Duda olha o sol, incomodada · E05',
      acoes=[duda(exp='preocupado', look=-1)], cam=dict(p=[1.6, .5, 1.4, 1.4, .55, 1.1], l=[.2, 1.8, -1.6], fov=58))
plano(30, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C22 · o sol forte no céu (bloom) sobre o carro',
      cam=dict(p=[.5, 1.0, 2.5, .3, 1.2, 2.1], l=[-4, 7, -14], fov=54, roll=[0, -4]))
plano(32, env='corteV', luz='interiorDia', fx=['solCola'], cena='CEN-125 · C02 push-in · os raios batem na cola, que fica cinza e racha (V05)',
      cam=dict(p=[-1.2, 1.6, 3.2, -.8, 1.4, 2.4], l=[0, .7, -1.5], fov=55))
plano(39, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C25 close · Duda aperta os olhos no sol forte · E05',
      acoes=[duda(exp='preocupado', look=-1)], cam=dict(p=[1.0, 1.85, .4, .95, 1.82, .2], l=[.75, 1.75, -.6], fov=44))
plano(43, env='corteV', luz='interiorDia', fx=['banda'], cena='CEN-125 · C07 · a borda preta aparece (V08 → V09)',
      cam=dict(p=[.6, 1.3, 3.4, .5, 1.25, 3.0], l=[0, 1.15, -1.5], fov=58))
plano(51, env='corteV', luz='interiorDia', fx=['sombra'], cena='CEN-125 · C17 · os raios param na faixa preta: a cola fica protegida',
      cam=dict(p=[-1.6, .9, 2.0, -1.3, .8, 1.6], l=[-.3, .5, -1.5], fov=52))
plano(56, env='corteV', luz='interiorDia', fx=['gruda'], cena='CEN-125 · C25 close · a cola agarra na faixa (V09)',
      cam=dict(p=[1.5, .55, -.6, 1.4, .5, -.8], l=[1.2, .35, -1.55], fov=44))
plano(63, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C07 · Duda encosta na borda e se queima · E04',
      acoes=[duda(x=-.2, z=.05, exp='neutro', pose='apontando', look=-1), dict(p='duda', exp='choque', pose='encolhido', kw=66)],
      cam=dict(p=[1.2, 1.35, 1.9, 1.0, 1.3, 1.6], l=[-.4, 1.0, -.6], fov=50), tremor=[.8, .3])
plano(72, env='corteV', luz='interiorDia', fx=['calor'], cena='CEN-125 · C02 push-in · preto vermelho de calor, vidro azul',
      cam=dict(p=[0, 1.3, 3.6, 0, 1.25, 3.0], l=[0, 1.15, -1.5], fov=58))
plano(79, env='corteV', luz='interiorDia', fx=['deforma'], cena='CEN-125 · C21 holandesa · o vidro entorta e treme', tremor=[.3, 1.2],
      cam=dict(p=[1.6, 1.0, 2.6, 1.4, .95, 2.3], l=[.1, .9, -1.5], fov=56, roll=[0, 9]))
plano(83, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C25 close · aí entram as bolinhas do vidro de verdade',
      cam=dict(p=[-.9, 1.42, .3, -.85, 1.38, .15], l=[-.75, 1.0, -.75], fov=38))
plano(87, env='corteV', luz='interiorDia', fx=['bolas'], cena='CEN-125 · C05 travelling (V17) · as bolinhas surgem em fileiras (V11)',
      cam=dict(p=[-1.2, .75, 1.4, .8, .75, 1.4], l=[-.8, .5, -1.5, .8, .5, -1.5], fov=50))
plano(91, env='corteV', luz='interiorDia', fx=['calorMacio'], cena='CEN-125 · C03 recuo · o calor vira degradê suave',
      cam=dict(p=[0, 1.1, 2.0, 0, 1.25, 3.4], l=[0, 1.1, -1.5], fov=58))
plano(95, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C02 push-in · as bolinhas fazem a passagem do preto para o vidro',
      cam=dict(p=[-1.9, 1.45, .45, -1.75, 1.4, .25], l=[-1.5, 1.0, -.7], fov=40))
plano(100, env='ruaC', luz='dia', fx=['limpa'], cena='CEN-124 · C25 close · as bolinhas de novo, no sol',
      cam=dict(p=[-2.3, 1.5, .25, -2.15, 1.45, .1], l=[-1.85, 1.0, -.7], fov=40))
plano(103, env='ruaC', luz='dia', fx=['dirige'], cena='CEN-124 · C20 drone subindo (V05) · o carro segue pela rua; Duda acena · E03',
      acoes=[duda(x=1.4, z=-.4, exp='feliz', pose='acenando')], cam=dict(p=[4.4, 1.6, 2.6, 5.2, 4.8, 4.2], l=[.4, .9, -.4, -.4, 0, .4], fov=54))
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
