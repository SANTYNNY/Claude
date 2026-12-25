#!/usr/bin/env python3
"""Roteiro de 'Por que o avião não voa em linha reta?' (roteiros/48-aviao-nao-voa-em-linha-reta.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 35.40
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {10: 'enorme?', 33: 'Pra', 73: 'pra', 77: 'Alasca.', 82: 'vento:'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
AL = 'interiorDia'
def davi(**k): return H('davi', **dict(dict(x=-1.0, z=-1.2, exp='neutro', look=1), **k))
def bia(**k): return H('bia', **dict(dict(x=.35, z=-1.5, exp='feliz', look=-1), **k))
MAPA = dict(p=[-.1, 1.85, -1.3, -.1, 1.85, -1.9], l=[-.2, 1.9, -6], fov=52)
GLOBO = dict(p=[1.3, 1.4, .5, 1.3, 1.36, .2], l=[1.3, 1.25, -1.0], fov=44)
plano(0, env='aula', luz=AL, fx=['rotaMapa'], cena='CEN-154 · C02 push-in (V04) · no mapa plano, o aviãozinho faz um arco enorme (V05)', cam=MAPA, r0=.4, rd=2.6)
plano(11, env='aula', luz=AL, fx=['rotaFeita'], cena='CEN-154 · C07 (V07) · Davi coça a cabeça, desconfiado · E18',
      acoes=[davi(exp='desconfiado', look=-1)], cam=dict(p=[-.4, 1.4, .6, -.45, 1.4, .35], l=[-1.0, 1.3, -1.2], fov=48))
plano(15, env='aula', luz=AL, fx=['rotaFeita'], cena='CEN-154 · C05 travelling (V17) · o mapa com a curva; Davi de costas olha',
      acoes=[davi(z=-2.6, look=1)], cam=dict(p=[-1.6, 1.5, -.2, -.6, 1.5, -.4], l=[-.6, 1.6, -6, .2, 1.6, -6], fov=52))
plano(18, env='aula', luz=AL, fx=['rotaFeita'], cena='CEN-154 · C11 (V04) · a comandante Bia entra sorrindo · E03',
      acoes=[davi(exp='desconfiado'), bia(x=1.6, walk=True, vx=-.9), dict(p='bia', walk=False, pose='apontando', kw=21)], cam=dict(p=[-.2, 1.45, 1.6, -.3, 1.45, 1.2], l=[-.3, 1.2, -1.4], fov=50))
plano(24, env='aula', luz=AL, fx=['gira'], cena='CEN-154 · C19 grua em arco (V03) · o globo gira: a Terra é redonda', cam=dict(p=[1.3, 1.4, .1, 1.3, 1.4, .1], l=[1.3, 1.22, -1.0], arc=[-20, 18], fov=48))
plano(28, env='aula', luz=AL, fx=['limpa'], cena='CEN-154 · C02 push-in (V04) · e o mapa é plano', cam=dict(p=[.3, 1.6, 1.2, .2, 1.7, -.2], l=[0, 1.8, -6], fov=50))
plano(33, env='aula', luz=AL, fx=['estica'], cena='CEN-154 · C02 · pra caber no papel, o norte do mapa estica (V05)', cam=dict(p=[0, 1.85, -2.0, 0, 1.85, -2.5], l=[0, 1.9, -6], fov=54))
plano(40, env='aula', luz=AL, fx=['esticado'], tremor=[.1, .2], cena='CEN-154 · C25 close (V04) · perto dos polos tudo fica enorme; Davi espantado · E16',
      acoes=[davi(z=-2.9, x=-.9, exp='espanto', look=1)], cam=dict(p=[-.2, 2.2, -2.9, -.25, 2.25, -3.3], l=[-.2, 2.35, -6], fov=50))
plano(44, env='aula', luz=AL, fx=['limpa'], cena='CEN-154 · C07 (V07) · Bia aponta o globo · E03',
      acoes=[bia(x=.4, z=-1.0, pose='apontando', look=1), davi(x=-.6, z=-.8, exp='neutro')], cam=dict(p=[.6, 1.45, 1.6, .5, 1.45, 1.3], l=[.5, 1.2, -1.0], fov=52))
plano(49, env='aula', luz=AL, fx=['barbante'], cena='CEN-154 · C25 close (V04) · o barbante vermelho se estica no globo, lá por cima', cam=GLOBO)
plano(55, env='aula', luz=AL, fx=['barbanteF'], cena='CEN-154 · C19 grua em arco · o caminho mais curto passa por cima', cam=dict(p=[1.3, 1.5, .0, 1.3, 1.5, .0], l=[1.3, 1.25, -1.0], arc=[22, -10], fov=42))
plano(63, env='aula', luz=AL, fx=['barbanteF'], cena='CEN-154 · C02 push-in · perto do polo (calota branca)', cam=dict(p=[1.2, 1.95, -.4, 1.22, 1.85, -.55], l=[1.3, 1.45, -1.0], fov=44))
plano(66, env='espaco', luz='noite', fx=['rotaTerra'], cena='CEN-143 · C20 drone (V05) · a rota curva por cima da Terra, o avião segue (V05)', cam=dict(p=[0, 13, 25, 0, 14, 22], l=[0, -4.5, -4], fov=46), rd=3.6)
plano(75, env='espaco', luz='noite', fx=['rotaTerra'], cena='CEN-143 · C02 push-in · passando perto do polo', cam=dict(p=[7, 9, 13, 6, 8, 11], l=[0, -2.5, -4], fov=48), r0k=.45)
plano(78, env='ceuAv', luz='dia', fx=['limpa'], cena='CEN-120 · C05 travelling (V17) · o avião entre as nuvens', cam=dict(p=[24, 6, 26, 18, 5, 26], l=[0, 0, 0, 1, 0, 0], fov=46))
plano(83, env='ceuAv', luz='dia', fx=['vento'], cena='CEN-120 · C20 drone (V05) · faixas de vento brilham lá no alto', cam=dict(p=[30, 14, 30, 24, 12, 24], l=[0, 0, -4], fov=52))
plano(90, env='ceuAv', luz='dia', fx=['carona'], cena='CEN-120 · C05 (V17) · o avião entra no rio de vento e pega carona (V03)', cam=dict(p=[10, 3, 22, 18, 3, 20], l=[2, 0, 0, 9, 0, 0], fov=48))
plano(97, env='aula', luz=AL, fx=['rotaFeita'], cena='CEN-154 · C07 · Davi e Bia comemoram · E03',
      acoes=[davi(x=-.5, z=-1.0, exp='feliz', pose='comemora'), bia(x=.4, z=-1.1, exp='feliz', pose='comemora')], cam=dict(p=[0, 1.4, 1.5, 0, 1.42, 1.25], l=[0, 1.25, -1.0], fov=52))
plano(99, env='aula', luz=AL, fx=['rotaFeita'], cena='CEN-154 · C03 recuo (V03) · o mapa com a curva: o caminho mais curto · E03',
      acoes=[davi(x=-.5, z=-1.0, exp='feliz', look=1), bia(x=.4, z=-1.1, exp='feliz', pose='acenando')], cam=dict(p=[0, 1.55, 1.0, 0, 1.75, 1.95], l=[0, 1.6, -4], fov=54))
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
