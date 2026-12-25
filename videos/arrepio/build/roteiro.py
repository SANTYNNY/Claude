#!/usr/bin/env python3
"""Roteiro de 'Por que a gente se arrepia?' (roteiros/47-por-que-a-gente-se-arrepia.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 34.19
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {18: 'pelinho', 60: 'pra', 83: 'música?'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
NINA = dict(x=-1.9, z=-.6)
def nina(i='nina', **k): return H(i, **dict(dict(NINA, exp='neutro', look=1), **k))
def gato(i='gato', **k): return H(i, **dict(dict(x=1.6, z=-.3, s=.5, exp='neutro', look=-1), **k))
QL = 'interiorDia'
SUP = dict(p=[.9, 1.3, .25, .75, 1.26, .05], l=[.55, 1.25, -.6], fov=46, foco=1.0)
plano(0, env='pele', luz=QL, fx=['sobe'], cena='CEN-152 · C25 close de lente aberta (V04) · os pelinhos do braço sobem um a um',
      cam=SUP, t0s=.5)
plano(5, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 manhã · C07 (V07) · Nina se arrepia, braços encolhidos · E16',
      acoes=[nina(exp='espanto', pose='encolhido')], cam=dict(p=[-1.3, 1.45, 1.6, -1.45, 1.45, 1.25], l=[-1.9, 1.3, -.6], fov=48))
plano(14, env='quartoDia', luz=QL, fx=['limpa'], trans='flash', cena='CEN-75 · C11 (V04) · o ancestral peludo acena, simpático · E03',
      acoes=[nina('peludo', exp='feliz', pose='acenando')], cam=dict(p=[-.9, 1.4, 1.9, -1.1, 1.45, 1.6], l=[-1.9, 1.2, -.6], fov=50))
plano(17, env='pele', luz=QL, fx=['deitado'], cena='CEN-152 · C02 push-in (V04) · a pele em corte: pelos deitados',
      cam=dict(p=[0, 1.5, 4.6, 0, 1.3, 3.8], l=[0, .6, -1.6], fov=46))
plano(22, env='pele', luz=QL, fx=['pulso'], cena='CEN-152 · C25 close (V04) · o músculo minúsculo rosado acende',
      cam=dict(p=[-.9, 1.0, 1.1, -.92, .98, .85], l=[-1.05, .9, -.1], fov=42))
plano(26, env='ruaInv', luz='dia', fx=['vento'], cena='CEN-153 · C05 travelling (V17) · Nina anda no vento frio, folhas voando, bafo · E05',
      acoes=[H('nina', x=.4, z=0, exp='preocupado', pose='encolhido', walk=True, vz=-.7, look=1)], cam=dict(p=[-1.0, 1.5, 2.4, -1.0, 1.5, 1.2], l=[.4, 1.2, -.2, .4, 1.2, -1.4], fov=50))
plano(29, env='ruaInv', luz='dia', fx=['vento'], tremor=[.12, .35], cena='CEN-153 · C21 holandesa (V04) · o susto: Nina pula · E04',
      acoes=[H('nina', x=.4, z=-.8, exp='choque', pose='encolhido', look=1)], cam=dict(p=[-.6, 1.45, 1.0, -.65, 1.45, .8], l=[.4, 1.35, -.8], fov=48, roll=[0, -8]))
plano(31, env='pele', luz=QL, fx=['puxa'], cena='CEN-152 · C17 (V07) · o músculo encolhe e puxa: o pelo fica em pé, a pele faz um carocinho (V04)',
      cam=dict(p=[1.8, 1.3, 2.4, 1.5, 1.25, 2.0], l=[-.2, .9, -.3], fov=44))
plano(41, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 · C07 (V07) · o gato Bolinha, peludo, no tapete',
      acoes=[gato(exp='feliz')], cam=dict(p=[1.0, .7, 1.0, 1.05, .68, .8], l=[1.6, .45, -.3], fov=46))
plano(47, env='pele', luz=QL, fx=['arQ'], cena='CEN-152 · C05 travelling (V17) · pelos em pé prendem bolinhas de ar quente',
      cam=dict(p=[-1.6, 1.45, 1.4, .8, 1.45, 1.4], l=[-1.4, 1.15, -.6, 1.0, 1.15, -.6], fov=44))
plano(55, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 · C16 lente aberta (V02) · Nina olha o gato · E18',
      acoes=[nina(exp='desconfiado'), gato(x=-1.2, z=.7, exp='desconfiado')], cam=dict(p=[-.8, .6, 1.95, -.85, .62, 1.75], l=[-1.65, .8, 0], fov=60))
plano(64, env='quartoDia', luz=QL, fx=['limpa'], tremor=[.05, .3], cena='CEN-75 · C16 lente aberta · o gato eriça e fica o dobro (V08 → V09) · bravo',
      acoes=[gato('gatoE', s=.78, exp='bravo')], cam=dict(p=[1.1, .7, 1.2, 1.15, .72, 1.05], l=[1.6, .65, -.3], fov=56))
plano(67, env='quartoDia', luz=QL, fx=['limpa'], trans='flash', cena='CEN-75 · C07 · o ancestral peludo, preocupado · E05',
      acoes=[nina('peludo', exp='preocupado')], cam=dict(p=[-1.3, 1.45, 1.6, -1.4, 1.45, 1.35], l=[-1.9, 1.3, -.6], fov=48))
plano(72, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 · C02 push-in · o pelo vai sumindo (troca seca em cortes, V10)',
      acoes=[nina('peludo', exp='choque')], cam=dict(p=[-1.2, 1.5, 2.0, -1.4, 1.45, 1.5], l=[-1.9, 1.3, -.6], fov=48))
plano(76, env='quartoDia', luz=QL, fx=['limpa'], trans='flash', cena='CEN-75 · C07 (V07) · no lugar dele, a Nina sem pelo · E16', acoes=[nina(exp='espanto', pose='encolhido')], cam=dict(p=[-1.5, 1.45, 1.6, -1.55, 1.45, 1.4], l=[-1.9, 1.3, -.6], fov=46))
plano(77, env='pele', luz=QL, fx=['sobe'], cena='CEN-152 · C02 · sobrou só o arrepio', cam=dict(p=[.9, 1.4, .5, .75, 1.3, .1], l=[.5, 1.25, -.6], fov=46, foco=1.0), t0s=.1)
plano(81, env='quartoDia', luz=QL, fx=['notas'], cena='CEN-75 · C19 grua em arco (V03) · Nina de fones, olhos fechados, notas no ar · E13',
      acoes=[nina('ninaF', x=-.6, z=.55, exp='alivio')], cam=dict(p=[-.6, 1.4, 1.95, -.6, 1.4, 1.95], l=[-.6, 1.3, .55], arc=[-16, 14], fov=48))
plano(87, env='pele', luz=QL, fx=['pulso'], cena='CEN-152 · C02 push-in · o alarme do corpo dispara e os pelos sobem',
      cam=dict(p=[0, 1.5, 3.0, 0, 1.35, 2.2], l=[0, .9, -1.6], fov=46))
plano(93, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 · C25 close (V04) · Nina pensa · E18',
      acoes=[nina(exp='desconfiado')], cam=dict(p=[-1.5, 1.48, .95, -1.55, 1.47, .8], l=[-1.9, 1.42, -.6], fov=46))
plano(100, env='quartoDia', luz=QL, fx=['limpa'], cena='CEN-75 · C03 recuo (V03) · Nina e o gato se olham e sorriem · E03',
      acoes=[nina(exp='feliz', look=1), gato(x=-1.5, z=.45, exp='feliz')], cam=dict(p=[-1.75, 1.05, 1.1, -1.6, 1.2, 1.95], l=[-1.8, .85, 0], fov=60))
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
