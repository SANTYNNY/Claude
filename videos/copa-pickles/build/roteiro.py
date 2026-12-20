#!/usr/bin/env python3
"""Roteiro de 'Raspar o cachorro no calor?' (roteiros/10-raspar-cachorro-no-calor.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 70.6
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {0: 'Raspou', 6: 'pra', 92: 'ofegando', 93: '', 120: 'tosar', 124: 'Poodle', 134: 'à', 143: 'pra', 185: 'pra', 187: 'tá'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
# cachorro de 4 patas (02-personagens, "Animais de 4 patas"): a cabeça fica ~0,5 m mais baixa que no molde em pé,
# então os planos centrados no cachorro descem a câmera (dp) e o alvo (dl)
DESCE = {6: (.4, .45), 24: (.45, .5), 75: (.45, .5), 78: (.2, .35), 84: (.45, .5), 107: (.45, .5), 153: (.45, .5), 177: (.4, .45), 184: (.45, .5),
         38: (.4, .5), 44: (.4, .5), 179: (.3, .45), 109: (.2, .3), 124: (.15, .2), 136: (.1, .2), 159: (.15, .25)}
def plano(w0, **k):
    k['w0'] = w0
    if w0 in DESCE:
        dp, dl = DESCE[w0]; c = k['cam']
        c['p'] = [v - dp if i % 3 == 1 else v for i, v in enumerate(c['p'])]
        c['l'] = [v - dl if i % 3 == 1 else v for i, v in enumerate(c['l'])]
        if 'm' in c: c['m'][1] -= dp
    P.append(k)

D = lambda i, **k: dict(dict(p=i, vis=True, s=.72), **dict(k, x=k.get('x', 0) - .15))   # -0,15 m: a cabeça (3/4) fica na frente do corpo          # cachorros: 72% do tamanho do molde humano
RE = lambda **k: dict(dict(p='re', vis=True), **k)
MESA = dict(x=0, z=-1.3, y=.9)                                     # em cima da mesa de tosa (CEN-71)
# ---------------- Bloco 1: gancho (pet shop, CEN-71) ----------------
plano(0, env='petshop', luz='interiorDia', fx=['tufos'], tit='RASPAR PRA REFRESCAR?', cena='CEN-71 · C16 · E05 · M09 · FX tufos',
      acoes=[D('thor', **MESA, exp='preocupado'), RE(x=-1.15, z=-1.0, exp='feliz', pose='segurando', prop='maquina', look=1)],
      cam=dict(p=[.4, .55, 2.6, .2, .7, 1.2], l=[-.3, 1.6, -1.3], fov=74))
plano(6, env='petshop', luz='interiorDia', fx=['tufos'], cena='CEN-71 · C25 · E14 · FX01',
      acoes=[D('thor', **MESA, exp='nervoso', look=-1)],
      cam=dict(p=[.15, 2.02, .55, .1, 2.0, .3], l=[0, 1.92, -1.3], fov=66))
plano(10, env='petshop', luz='interiorDia', fx=['tufos'], tremor=[.5, .3], cena='CEN-71 · C21 · E04 · FX tufos (V08)',
      acoes=[D('thorR', **MESA, exp='choque'), RE(x=-1.15, z=-1.0, exp='espanto', pose='segurando', prop='maquina', look=1)],
      cam=dict(p=[.9, 1.8, 1.4, .7, 1.75, 1.0], l=[-.3, 1.6, -1.3], roll=[0, -8], fov=52))
plano(15, env='petshop', luz='interiorDia', fx=['limpa'], cena='CEN-71 · C07 · E03 · M05',
      acoes=[RE(x=-.6, z=-.9, exp='feliz', pose='cintura')],
      cam=dict(p=[-.4, 1.85, 1.7, -.5, 1.82, 1.4], l=[-.6, 1.7, -.9]))
plano(18, env='calcada', luz='dia', fx=['casaco'], cena='CEN-72 · C01 · E14 → E13 (kw pronto) · M07',
      acoes=[D('thorC', x=.3, z=-2.4, y=.12, exp='nervoso'), dict(p='thorC', vis=False, kw=23), D('thor', x=.3, z=-2.4, y=.12, exp='alivio', vis=False), dict(p='thor', vis=True, kw=23)],
      cam=dict(p=[.6, 1.3, 1.4, .5, 1.3, .6], l=[.3, 1.2, -2.4], fov=50))
plano(24, env='calcada', luz='dia', fx=['limpa'], cena='CEN-72 · C07 · E13',
      acoes=[D('thor', x=.3, z=-2.4, y=.12, exp='alivio')],
      cam=dict(p=[.45, 1.36, -.55, .4, 1.36, -.8], l=[.3, 1.3, -2.4]))
# ---------------- Bloco 2: o pelo é isopor ----------------
plano(25, env='corte', luz='dia', fx=['cortePop'], trans='flash', tit='PELO = ISOPOR', cena='C08 mergulho · CEN-73 · C04 · FX rótulos (V11)',
      cam=dict(p=[1.2, 4.2, 9, -.8, .5, 5.6], l=[0, 1.0, 0, -.8, .3, 0], fov=50))
plano(34, env='calcada', luz='dia', fx=['isopor'], cena='CEN-72 · C19 · E02 · FX isopor (V11)',
      acoes=[D('thor', x=-.3, z=-2.6, y=.12, exp='deboche', look=1)],
      cam=dict(p=[-1.8, 1.0, .4, 1.8, 1.1, .2], m=[0, 3.2, 1.6], l=[.3, 1.1, -2.5], fov=50))
plano(38, env='petshop', luz='interiorDia', fx=['limpa'], cena='CEN-71 · C05 · E15 · M11 (V11 por nome)',
      acoes=[D('husky', x=-1.5, z=-.1, exp='deboche', vis=False), dict(p='husky', vis=True, kw=43)],
      cam=dict(p=[-2.1, 1.1, 2.8, -1.5, 1.1, 2.6], l=[-1.55, 1.0, -.1, -1.35, 1.0, -.1], fov=50))
plano(44, env='petshop', luz='interiorDia', fx=['limpa'], cena='CEN-71 · C05 · E03 · M11 (V11 por nome)',
      acoes=[D('husky', x=-1.5, z=-.1, exp='deboche'), D('golden', x=-.5, z=-.1, exp='feliz'),
             D('pastor', x=.5, z=-.1, exp='determinado', vis=False), dict(p='pastor', vis=True, kw=45),
             D('thor', x=1.5, z=-.1, exp='feliz', vis=False), dict(p='thor', vis=True, kw=48)],
      cam=dict(p=[-.7, 1.15, 3.6, .7, 1.15, 3.6], l=[-.5, 1.0, -.1, .6, 1.0, -.1], fov=55))
plano(49, env='corte', luz='dia', fx=['subpelo'], cena='CEN-73 · C18 troca de foco · FX subpelo',
      cam=dict(p=[-1.6, .55, 3.0, -1.2, .5, 2.4], l=[-1.4, .4, 0], fov=46, foco=[1.2, 2.6], ab=1.6))
plano(56, env='corte', luz='noite', fx=['frio'], tit='FRIO: GUARDA O CALOR', cena='CEN-73 noite · C03 · FX setas de calor (V05) + neve',
      cam=dict(p=[0, 1.2, 6.2, 0, 1.2, 6.2], l=[0, .6, 0], arc=[-12, 10], fov=50))
plano(64, env='corte', luz='dia', fx=['calor'], tit='CALOR: BARRA O SOL', cena='CEN-73 · C01 · FX setas de sol (V05)',
      cam=dict(p=[.5, 2.0, 7.4, .4, 1.9, 6.4], l=[.2, 1.4, 0], fov=50))
# ---------------- Bloco 3: cachorro não sua ----------------
plano(75, env='calcada', luz='dia', fx=['limpa'], tit='CACHORRO NÃO SUA', cena='CEN-72 · C25 · E18',
      acoes=[D('thor', x=.3, z=-2.4, y=.12, exp='desconfiado')],
      cam=dict(p=[.38, 1.38, -1.05, .35, 1.37, -1.25], l=[.3, 1.32, -2.4], fov=66))
plano(78, env='calcada', luz='dia', fx=['suor'], cena='CEN-72 · C24 · E05 (Rê suando FX01) · E09 Thor',
      acoes=[RE(x=-.32, z=-.5, y=.12, exp='preocupado', look=1), D('thor', x=.5, z=-2.8, y=.12, exp='tedio', look=-1)],
      cam=dict(p=[.1, 1.6, 1.1, .05, 1.6, .85], l=[.4, 1.25, -2.8], fov=46, ab=1.6))
plano(84, env='calcada', luz='dia', fx=['limpa'], cena='CEN-72 · C07 · E03 língua de fora · M12 ofego (V06)',
      acoes=[D('thorL', x=.3, z=-2.4, y=.12, exp='feliz')],
      cam=dict(p=[.5, 1.3, -.35, .45, 1.3, -.7], l=[.3, 1.26, -2.4]))
plano(94, env='calcada', luz='dia', fx=['patas'], cena='CEN-72 · C23 vista de cima · FX pegadas úmidas',
      cam=dict(p=[.6, 3.2, 1.2, .5, 2.9, .4], l=[.35, .1, -1.9], arc=[-10, 12], fov=48))
# ---------------- Bloco 4: sem pelo ----------------
plano(97, env='corte', luz='dia', fx=['raspa'], tit='SEM PELO', cena='CEN-73 · C05 · FX máquina raspando (V05)',
      cam=dict(p=[-2.4, 1.2, 5.2, 2.2, 1.2, 5.2], l=[-2.2, .5, 0, 2.2, .5, 0], fov=50))
plano(104, env='corte', luz='dia', fx=['queima'], cena='CEN-73 · C01 · FX sol direto na pele (V05) → pele vermelha',
      cam=dict(p=[0, 2.0, 6.6, 0, 1.8, 5.6], l=[0, .8, 0], fov=50))
plano(107, env='calcada', luz='dia', fx=['camarao'], cena='CEN-72 · C22 vertigem · E04 · FX camarão (V11)',
      acoes=[D('thorQ', x=.3, z=-2.4, y=.12, exp='choque')],
      cam=dict(p=[.4, 1.3, 2.2, .35, 1.3, -.9], l=[.3, 1.2, -2.4], fov=[22, 62]))
plano(109, env='petshop', luz='interiorDia', fx=['limpa'], cena='CEN-71 · C17 primeiro plano (frascos) · E16',
      acoes=[D('thorF', **MESA, exp='espanto', look=-1)],
      cam=dict(p=[1.9, 1.75, .3, 1.6, 1.75, .1], l=[0, 1.7, -1.3], fov=48, ab=1.4))
# ---------------- Bloco 5: pode tosar? ----------------
plano(117, env='petshop', luz='interiorDia', fx=['proibido'], tit='PODE TOSAR?', cena='CEN-71 · C07 · E18 · FX placa (V11)',
      acoes=[RE(x=-.4, z=-.9, exp='desconfiado', pose='segurando', prop='tesoura')],
      cam=dict(p=[-.2, 1.9, 1.9, -.25, 1.88, 1.5], l=[-.3, 1.8, -.9]))
plano(123, env='petshop', luz='interiorDia', fx=['nao'], tremor=[.2, .3], cena='CEN-71 · C11 · E15 · FX carimbo NÃO (V08)',
      acoes=[RE(x=-.4, z=-.9, exp='determinado', pose='apontando')],
      cam=dict(p=[-.2, 1.9, 1.2, -.22, 1.9, 1.05], l=[-.2, 1.9, -.9]))
plano(124, env='petshop', luz='interiorDia', fx=['limpa'], cena='CEN-71 · C05 · E03 · E02',
      acoes=[D('pipoca', x=-.45, z=-1.3, y=.9, exp='feliz'), D('york', x=.45, z=-1.3, y=.9, exp='deboche', s=.6)],
      cam=dict(p=[-.9, 1.85, 1.4, .7, 1.85, 1.4], l=[-.3, 1.7, -1.3, .3, 1.7, -1.3], fov=48))
plano(131, env='corte', luz='dia', fx=['rente'], cena='CEN-73 · C07 · FX máquina rente à pele + placa (V04/V11)',
      cam=dict(p=[-.9, 1.3, 4.6, -.8, 1.2, 4.0], l=[-.6, .9, 0], fov=50))
plano(136, env='petshop', luz='interiorDia', fx=['escova'], tit='O SEGREDO: ESCOVAR', cena='CEN-71 · C03 · E13 · M09 escova (V06)',
      acoes=[D('thor', **MESA, exp='alivio'), RE(x=-1.0, z=-1.0, exp='feliz', pose='segurando', prop='escova', look=1)],
      cam=dict(p=[0, 2.0, 2.8, 0, 2.0, 2.8], l=[-.4, 1.6, -1.2], arc=[-16, 14], fov=50))
plano(148, env='corte', luz='dia', fx=['pontas'], cena='CEN-73 · C07 · FX tesoura nas pontas (V05)',
      cam=dict(p=[-1.4, 2.4, 4.2, 1.2, 2.4, 4.2], l=[-1.4, 1.6, 0, 1.2, 1.6, 0], fov=50))
plano(153, env='petshop', luz='interiorDia', fx=['excecao'], cena='CEN-71 · C07 · E05 · FX placa (V11)',
      acoes=[D('thorN', **MESA, exp='preocupado')],
      cam=dict(p=[.15, 2.0, .8, .1, 1.98, .5], l=[0, 1.9, -1.3]))
plano(159, env='petshop', luz='interiorDia', fx=['tufos'], cena='CEN-71 · C01 · E13 · E03 · M09',
      acoes=[D('thorN', **MESA, exp='alivio'), RE(x=-1.15, z=-1.0, exp='feliz', pose='segurando', prop='maquina', look=1)],
      cam=dict(p=[.2, 1.75, 2.6, .1, 1.75, 1.9], l=[-.4, 1.55, -1.2]))
# ---------------- Bloco 6: no calor ----------------
plano(165, env='salaCasa', luz='interiorDia', fx=['limpa'], tit='NO CALOR', cena='CEN-74 · C20 · E13 · luz de persiana',
      acoes=[D('thor', x=-.2, z=-.8, exp='alivio')],
      cam=dict(p=[1.6, 3.6, 3.6, .5, 1.3, 1.6], l=[-.2, 0, -1.5, -.1, 1.0, -.8], fov=[60, 48]))
plano(169, env='salaCasa', luz='interiorDia', fx=['agua'], cena='CEN-74 · C17 tigela em primeiro plano · E03',
      acoes=[D('thor', x=-.2, z=-1.4, exp='feliz')],
      cam=dict(p=[1.05, .55, .45, 1.0, .58, .3], l=[-.1, .9, -1.4], fov=50, foco=2.2, ab=1.5))
plano(171, env='calcada', luz='alvorada', fx=['limpa'], cena='CEN-72 fim de tarde · C05 · M02 caminhada (V06)',
      acoes=[RE(x=-.2, z=-1.0, y=.12, exp='feliz', walk=True, vz=-.5), D('thor', x=.6, z=-1.6, y=.12, exp='feliz', walk=True, vz=-.5)],
      cam=dict(p=[2.4, 1.4, 1.6, 2.2, 1.4, .4], l=[.2, 1.1, -1.4, .2, 1.1, -2.6], fov=52))
# ---------------- Bloco 7: chamada final ----------------
plano(177, env='petshop', luz='interiorDia', fx=['limpa'], tit='', cena='CEN-71 · C25 · E02',
      acoes=[D('thor', **MESA, exp='deboche')],
      cam=dict(p=[.12, 2.0, .45, .1, 2.0, .25], l=[0, 1.95, -1.3], fov=64))
plano(179, env='petshop', luz='interiorDia', fx=['times'], tit='TIME TOSA OU TIME PELÚCIA?', cena='CEN-71 · C01 · E03 × E02 · FX placas (V11)',
      acoes=[D('thorR', x=-.45, z=-.1, exp='feliz'), D('thor', x=.75, z=-.1, exp='deboche')],
      cam=dict(p=[-.05, 1.35, 4.2, -.05, 1.35, 3.6], l=[-.05, 1.35, -.1], fov=50))
plano(184, env='petshop', luz='interiorDia', fx=['limpa'], tit='', cena='CEN-71 · C07 · E21 piscada',
      acoes=[D('thor', **MESA, exp='feliz'), dict(p='thor', exp='piscada', kw=191)],
      cam=dict(p=[.2, 2.0, 1.2, .1, 1.98, .7], l=[0, 1.92, -1.3]))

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
