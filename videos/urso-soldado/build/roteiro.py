#!/usr/bin/env python3
"""Roteiro de 'O Urso que Virou Soldado' (roteiros/03-urso-soldado.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 66.43
# grafia do roteiro (o reconhecimento separou números e errou palavras)
TXT = {23: 'Wojtek,', 72: 'Wojtek', 120: 'Wojtek'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

WS = 1.15   # Wojtek adulto é maior que os soldados
W = dict(p='wojtek', vis=True, s=WS)
# ---------------- Bloco 1: gancho (Monte Cassino, CEN-42) ----------------
plano(0, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C04 · FX15',
      cam=dict(p=[-6, 9, 14, -4, 5, 9], l=[0, 6, -50, 0, 4, -40], c='pico'))
plano(2, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C05 · E05 · M11',
      acoes=[dict(p='kuba', vis=True, x=0, z=.5, exp='preocupado', pose='encolhido')],
      g={'kuba': [[-1.6, .6], [1.5, .4]]},
      cam=dict(p=[-3, 1.4, 4.5, 2, 1.4, 4.5], l=[-3, 1.2, 0, 2, 1.2, 0], c='pico'))
plano(9, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C01 · M02 (cabeça fora do quadro)',
      acoes=[dict(W, x=0, z=-3, exp='determinado', pose='segurando', prop='caixa', walk=True, vx=.5)],
      cam=dict(p=[1.0, .35, -1.2, .9, .35, -1.5], l=[.3, .55, -3], c='pico'))
plano(16, env='cassino', luz='dia', fx=['boom'], cena='CEN-42 · C07 · E04 · FX03 (V08)',
      acoes=[dict(p='kuba', vis=True, x=-1.5, z=-4.5, exp='preocupado', pose='encolhido'), dict(p='kuba', t=.38, exp='choque')],
      cam=dict(p=[1, 1.5, 1, .6, 1.4, .4], l=[-2, 1.3, -5], c='pico'))
plano(19, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C07 · E02 · M03',
      acoes=[dict(p='kuba', vis=True, x=0, z=-2, exp='deboche', pose='apontando', look=1)],
      cam=dict(p=[.3, 1.75, .5, .15, 1.75, .1], l=[0, 1.62, -2], c='pico'))
plano(24, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C07 · E02 · aparece V11',
      acoes=[dict(W, t=.05, x=2, z=-3, exp='deboche', pose='segurando', prop='caixa')],
      cam=dict(p=[2, 2.0, .5, 2, 2.0, .1], l=[2, 2.0, -3], c='pico'))
# ---------------- Bloco 2: a origem (deserto do Irã, CEN-43) ----------------
plano(29, env='deserto', luz='dia', trans='fusao', cena='FUS · CEN-43 · C01 · E03',
      acoes=[dict(p='wojtek', vis=True, s=.55, x=0, z=-1.5, exp='feliz', pose='segurando', prop='mamadeira'),
             dict(p='kuba', vis=True, x=-.9, z=-1.7, exp='feliz', pose='cintura')],
      cam=dict(p=[.2, 1.1, 2.4, .1, 1.05, 1.6], l=[-.3, .9, -1.6], c='pico'))
plano(38, env='deserto', luz='dia', cena='CEN-43 · C04 · M02 · M11',
      acoes=[dict(p='wojtek', vis=True, s=.65, x=-.4, z=-2, exp='feliz', pose='parado', walk=True, vx=.5),
             dict(p='kuba', vis=True, x=-1.4, z=-2.2, exp='feliz', pose='parado', walk=True, vx=.5)],
      g={'kuba': [[-3, -5], [2.5, -6]]},
      cam=dict(p=[-6, 5, 8, -4, 3, 6], l=[0, 1, -4], c='pico'))
plano(43, env='deserto', luz='dia', cena='CEN-43 · C07 · E11 · M03',
      acoes=[dict(W, x=0, z=-1.5, exp='descolado', pose='segurando', prop='cerveja')],
      cam=dict(p=[.3, 1.9, 1.6, .2, 1.95, 1.0], l=[0, 1.8, -1.5], c='pico'))
plano(46, env='deserto', luz='dia', cena='CEN-43 · C06 · E02 · M03',
      acoes=[dict(W, x=0, z=-1.5, exp='malicia', pose='segurando', prop='cigarro')],
      cam=dict(p=[-.6, 1.9, 1.4, -.4, 1.9, 1.2], l=[-1, 1.8, -1.5, .2, 1.9, -1.5], c='pico'))
plano(48, env='deserto', luz='dia', tremor=[.3, .4], cena='CEN-43 · C05 · E03 · E08 · M03 · V08',
      acoes=[dict(W, x=0, z=-2, exp='feliz', pose='punho'), dict(p='kuba', vis=True, x=-.9, z=-1.8, exp='esforco', pose='puxando')],
      cam=dict(p=[-2.5, 1.4, 2, 1.5, 1.4, 2], l=[-.6, 1.3, -2, -.2, 1.3, -2], c='pico'))
# ---------------- Bloco 3: a regra e a quebra (cais CEN-44, alistamento CEN-45) ----------------
plano(55, env='cais', luz='dia', trans='chicote', cena='CHI · CEN-44 · C01 · E05',
      acoes=[dict(p='kuba', vis=True, x=0, z=-2, exp='preocupado', pose='parado'), dict(W, x=1, z=-2.3, exp='neutro', pose='parado')],
      cam=dict(p=[0, 1.7, 2.4, 0, 1.7, 1.6], l=[.4, 1.4, -2.2], c='pico'))
plano(59, env='cais', luz='dia', fx=['proib'], cena='CEN-44 · C11 · E06 · M04 · FX15 (V11)',
      acoes=[dict(p='bartek', vis=True, x=2.8, z=-4.6, exp='bravo', pose='cruzados')],
      cam=dict(p=[1, 1.8, 1.5, 1.6, 1.7, .2], l=[3.2, 1.6, -4.4], c='pico'))
plano(67, env='cais', luz='dia', cena='CEN-44 · C07 · E18 · M03',
      acoes=[dict(p='kuba', vis=True, x=0, z=-2, exp='malicia', pose='cintura')],
      cam=dict(p=[.2, 1.75, .4, .1, 1.75, 0], l=[0, 1.65, -2], c='pico'))
plano(69, env='alistamento', luz='interiorDia', fx=['alista'], cena='CEN-45 · C07 · FX03 · V08 → V09',
      acoes=[dict(p='bartek', vis=True, x=0, z=-1.0, exp='determinado', pose='parado')],
      cam=dict(p=[.2, 2.9, 1.6, .1, 2.7, 1.3], l=[.05, 1.05, .15], c='pico'))
plano(72, env='alistamento', luz='interiorDia', fx=['alistado'], cena='CEN-45 · C01 · E15 · M03',
      acoes=[dict(W, x=-.3, z=.9, exp='determinado', pose='cintura'), dict(p='bartek', vis=True, x=.4, z=-1.0, exp='feliz', pose='parado')],
      cam=dict(p=[.4, 1.9, 2.6, .3, 1.9, 2.3], l=[0, 1.55, 0], c='pico', fov=55))
plano(76, env='alistamento', luz='interiorDia', fx=['alistado'], cena='CEN-45 · C01 · E03 · M03',
      acoes=[dict(W, x=-.3, z=.9, exp='feliz', pose='comemora')],
      cam=dict(p=[-.3, 2.0, 2.55, -.3, 2.0, 2.1], l=[-.3, 1.9, .9], c='pico'))
# ---------------- Bloco 4: a prova (Monte Cassino) ----------------
plano(83, env='cassino', luz='dia', fx=['fumaca'], trans='fusao', cena='FUS · CEN-42 · C05 · E08 · M11',
      acoes=[dict(p='kuba', vis=True, x=-1, z=-3, exp='esforco', pose='segurando', prop='caixa', walk=True, vz=-.4)],
      g={'kuba': [[.5, -4.5], [2, -6], [-2.5, -6.5]]}, gm={'kuba': [0, -.6]},
      cam=dict(p=[-4, 1.5, 2, 2, 1.5, 2], l=[-3, 1.2, -4, 2, 1.2, -4], c='pico'))
plano(88, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C07 · E16 · olhar V07',
      acoes=[dict(W, x=3, z=-2, exp='espanto', pose='parado', look=-1)],
      cam=dict(p=[3, 2.0, .8, 3, 2.0, .4], l=[3, 2, -2], c='pico'))
plano(93, env='cassino', luz='dia', fx=['fumaca'], cena='CEN-42 · C01 · E15 · M03',
      acoes=[dict(W, x=3.0, z=-.4, exp='determinado', pose='segurando', prop='caixa')],
      cam=dict(p=[1.8, 1.6, 2.8, 2.1, 1.6, 2.0], l=[3.2, 1.4, -.6], c='pico'))
plano(96, env='cassino', luz='dia', fx=['boom'], cena='CEN-42 · C05 · E15 · M02 · FX03',
      acoes=[dict(W, x=3, z=-2, exp='determinado', pose='segurando', prop='caixa', walk=True, vx=-1.2)],
      cam=dict(p=[2, 1.6, 3, -1, 1.6, 3], l=[2.5, 1.4, -2, -.5, 1.4, -2], c='pico'))
plano(99, env='cassino', luz='dia', fx=['empilha', 'fumaca'], cena='CEN-42 · C07 · E16 · V08 → V09',
      acoes=[dict(p='kuba', vis=True, x=1.8, z=-1.3, exp='espanto', pose='parado', look=1)],
      cam=dict(p=[2.2, 1.4, 1.6, 2.4, 1.45, 1.2], l=[3.3, 1.1, -1.5], c='pico'))
# ---------------- Bloco 5: consequência (o símbolo) ----------------
plano(103, env='deserto', luz='dia', cena='CEN-43 · C04 · E03 · M11',
      acoes=[dict(p='kuba', vis=True, x=0, z=-2, exp='feliz', pose='comemora')],
      g={'kuba': [[-1.5, -2.6], [1.4, -2.4], [-.7, -3.6], [.8, -3.8]]},
      cam=dict(p=[0, 3.5, 5, 0, 2.2, 3.2], l=[0, 1.3, -2.5], c='pico'))
plano(109, env='deserto', luz='dia', fx=['emblema'], cena='CEN-43 · C01 · FX15 (V11)',
      cam=dict(p=[0, 2.3, 5.2, 0, 2.3, 4.3], l=[0, 2.3, -1], c='pico'))
plano(113, env='deserto', luz='dia', cena='CEN-43 · C07',
      cam=dict(p=[7.6, 1.9, 1.9, 6.7, 1.75, 1.3], l=[3.93, 1.5, -.3], c='pico'))
plano(120, env='deserto', luz='dia', cena='CEN-43 · C01 · E15 · E03 · M03',
      acoes=[dict(W, x=.3, z=-2.2, exp='determinado', pose='cintura'), dict(p='bartek', vis=True, x=-1, z=-2, exp='feliz', pose='apontando')],
      cam=dict(p=[0, 1.8, 2.6, 0, 1.8, 1.8], l=[-.2, 1.6, -2.1], c='pico'))
# ---------------- Bloco 6: o fim da vida (zoológico, CEN-46) ----------------
plano(126, env='zoo', luz='dia', trans='fusao', cena='FUS · CEN-46 · C04 · E13',
      acoes=[dict(W, x=0, z=-6, exp='alivio', pose='parado')],
      cam=dict(p=[0, 4, 8, 0, 2.6, 5.5], l=[0, 1, -8], c='pico'))
plano(130, env='zoo', luz='dia', cena='CEN-46 · C07 · FX15',
      cam=dict(p=[3.8, 1.9, 8.6, 4.4, 1.75, 7.6], l=[4.5, 1.5, 1.75], c='pico'))
plano(134, env='zoo', luz='dia', cena='CEN-46 · C05 · E13 · M11',
      acoes=[dict(p='veterano', vis=True, x=0, z=2.6, exp='alivio', pose='segurando', prop='cigarro')],
      g={'veterano': [[-1.4, 2.7], [1.5, 2.6]]},
      cam=dict(p=[-1, 1.8, -1.5, 1, 1.8, -1.5], l=[-1, 1.6, 2.4, 1, 1.6, 2.4], c='pico'))
plano(138, env='zoo', luz='dia', fx=['cigJoga'], cena='CEN-46 · C01 · E03 · M03',
      acoes=[dict(W, x=.6, z=-3.4, exp='feliz', pose='parado'), dict(p='wojtek', t=.9, pose='segurando', prop='cigarro')],
      cam=dict(p=[2.8, 2.0, 1.0, 2.4, 1.9, .4], l=[.8, 1.5, -3], c='pico'))
# ---------------- Bloco 7: o fecho (volta ao gancho) ----------------
plano(142, env='deserto', luz='alvorada', trans='fusao', cena='FUS · CEN-43 · C04',
      acoes=[dict(W, x=.6, z=-2, exp='feliz', pose='parado'), dict(p='kuba', vis=True, x=-.6, z=-2, exp='feliz', pose='parado')],
      cam=dict(p=[0, 3, 6, 0, 2, 4.4], l=[0, 1.2, -2], c='pico'))
plano(144, env='deserto', luz='alvorada', cena='CEN-43 · C15 · E11 · M12',
      acoes=[dict(W, x=0, z=-2, exp='descolado', pose='erguendo', prop='caixa')],
      cam=dict(p=[.6, .4, .6, .8, .45, .2], l=[0, 2.4, -2], c='pico'))
plano(150, env='deserto', luz='alvorada', cena='CEN-43 · C07 · E02',
      acoes=[dict(W, x=0, z=-2, exp='deboche', pose='cintura')],
      cam=dict(p=[0, 2.0, .9, 0, 2.0, .5], l=[0, 2.0, -2], c='pico'))
plano(154, env='deserto', luz='alvorada', cena='CEN-43 · C07 · E02 → piscada · M03',
      acoes=[dict(W, x=0, z=-2, exp='deboche', pose='segurando', prop='cerveja'), dict(p='wojtek', kw=156, exp='piscada')],
      cam=dict(p=[.2, 2.0, .6, .2, 2.0, .35], l=[0, 1.95, -2], c='pico'))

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
