#!/usr/bin/env python3
"""'Não gostei do filme': um plano por ação, tudo em CEN-100 (sala de cinema lotada). Gera build/roteiro.json."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
CORTES = [0, 2.6, 4.4, 6.5, 7.4, 10.3, 12.3, 14.4]
Y = -.28
def dupla(l, k, lt=(), kt=()):
    a = [dict(dict(p='levi', vis=True, x=-.5, z=0, y=Y, pose='cruzados', exp='tedio'), **l), dict(dict(p='kayke', vis=True, x=.5, z=0, y=Y, pose='colo', exp='feliz'), **k)]
    return a + [dict(p='levi', **d) for d in lt] + [dict(p='kayke', **d) for d in kt]
def coro(exp, ids=range(1, 9), t=0): return [dict(p=f'p{i}', exp=exp, t=t) for i in ids]
base = coro('feliz', (1, 3, 6, 7)) + coro('neutro', (2, 5, 8)) + coro('espanto', (4,))
P = [
 dict(cena='CEN-100 · C20 drone que desce até os dois (V05) · E09 Levi · E03 Kayke · coro M11', acoes=base + dupla({}, {}),
      cam=dict(p=[.9, 3.5, 7.6, .1, 1.75, 4.7], l=[0, 1.5, -2, 0, .95, 0], c='V05', fov=54)),
 dict(cena='CEN-100 · C02 push-in frontal (V02) · Levi revira os olhos e olha para o Kayke (V07)', acoes=base + dupla(dict(exp='revira'), {}, lt=[dict(t=.95, exp='desconfiado', look=1)]),
      cam=dict(p=[0, 1.6, 3.5, 0, 1.5, 3.15], l=[0, 1.12, 0, 0, 1.12, 0], c='V02', fov=60)),
 dict(cena='CEN-100 · C07 frontal nos dois (V07) · fala do Levi', acoes=base + dupla(dict(exp='reclama', look=.8), {}, lt=[dict(t=1.7, exp='tedio')], kt=[dict(t=.75, look=-1, exp='neutro')]),
      cam=dict(p=[-.1, 1.5, 3.1, -.08, 1.45, 2.8], l=[-.05, 1.1, 0, -.04, 1.1, 0], c='V07', fov=60), cap=[[.25, 'Kayke,'], [.65, 'não gostei'], [1.05, 'do filme.'], [1.75, '']]),
 dict(cena='CEN-100 · C25 close de lente aberta (V04) · E04 Kayke', acoes=base + dupla(dict(look=1), dict(exp='choque', look=-.6)),
      cam=dict(p=[.42, 1.4, 1.75, .46, 1.36, 1.3], l=[.44, 1.12, 0, .48, 1.16, 0], c='V04', fov=54)),
 dict(cena='CEN-100 · C02 frontal nos dois (V04) · Kayke explode, braços para cima (V10) · FX25 pipoca voa', fx=['pipoca'], pipT=1.55,
      acoes=base + dupla(dict(look=1), dict(exp='exaspera', look=-1, pose='colo'), lt=[dict(t=1.6, exp='choque')], kt=[dict(t=1.5, pose='revolta')]) + coro('espanto', (1, 2, 3, 5, 7), 1.7),
      cam=dict(p=[.06, 1.5, 3.15, .04, 1.5, 2.9], l=[.02, 1.12, 0, .02, 1.16, 0], c='V04', fov=61), cap=[[.12, 'Ah, Levi,'], [1.55, 'pelo amor'], [2.0, 'de Deus!']]),
 dict(cena='CEN-100 · C02 frontal nos dois (V02) · Kayke aponta a SAÍDA (V10)',
      acoes=coro('espanto') + dupla(dict(look=1, exp='choque'), dict(exp='exaspera', look=-1, pose='fora')),
      cam=dict(p=[.12, 1.5, 3.3, .14, 1.48, 3.1], l=[.1, 1.25, 0, .12, 1.25, 0], c='V02', fov=62), cap=[[.12, 'Pode ir'], [.5, 'embora,'], [1.0, 'então!']]),
 dict(cena='CEN-100 · C03 recuo (V03) · a sala inteira encara o Levi (E18, E16) · E05 Levi',
      acoes=coro('desconfiado') + coro('bravo', (2, 6)) + dupla(dict(exp='preocupado', look=0, pose='encolhido'), dict(exp='bravo', look=-1, pose='colo')),
      cam=dict(p=[0, 1.55, 3.1, .2, 2.5, 5.4], l=[0, 1.0, 0, 0, 1.25, -1], c='V03', fov=54)),
]
R = []
for i, s in enumerate(P):
    R.append(dict(dict(t0=CORTES[i], dur=round(CORTES[i + 1] - CORTES[i], 3), env='cinema', luz='interior', fx=[], cap=[], trans='corte'), **s))
R[0]['cap'] = [[0, '']]
for s in R:
    if not s['cap']: s['cap'] = [[0, '']]
(AQUI / 'roteiro.json').write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(len(R), 'planos,', CORTES[-1], 's')
