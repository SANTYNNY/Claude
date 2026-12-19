#!/usr/bin/env python3
"""Roteiro de 'O Urso que Virou Soldado' (roteiros/03-homem-aviao.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 59.0
# grafia do roteiro (o reconhecimento separou números e errou palavras)
TXT = {13: 'Lotito,', 21: 'Mangetout:', 23: 'Senhor', 24: 'Come-Tudo.', 25: '', 26: 'Pra', 69: 'e talheres.',
       72: 'dezoito', 74: 'sete', 99: 'dois', 105: 'nove', 124: 'Senhor', 125: 'Come-Tudo', 126: ''}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

M = dict(p='michel', vis=True)
D = dict(p='medico', vis=True)
# plateia sentada (cartões do elenco em coro, M11): fileiras atrás da boca de cena
PLAT = {'publico': [[-5.4 + i * 2.4, 4.4 + (i % 2) * 2.8, -.35 + (i % 2) * .5, .92] for i in range(5)] + [[-4.2 + i * 2.4, 5.8 + (i % 2) * 2.8, -.1 + (i % 2) * .5, .92] for i in range(4)],
        'publico2': [[-4.2 + i * 2.4, 4.4 + (i % 2) * 2.8, -.35 + (i % 2) * .5, .92] for i in range(5)] + [[-5.4 + i * 2.4, 5.8 + (i % 2) * 2.8, -.1 + (i % 2) * .5, .92] for i in range(4)]}
# ---------------- Bloco 1: gancho (hangar, CEN-54) ----------------
plano(0, env='hangar', luz='interiorDia', fx=['av0'], cena='CEN-54 · C04 · E02 · M09',
      acoes=[dict(M, x=0, z=-2.2, exp='deboche', pose='erguendo', prop='garfo')],
      cam=dict(p=[-5, 6.5, 7, -2.2, 2.6, 3.4], l=[0, 2.2, -7, 0, 1.5, -3], c='pico'))
plano(6, env='hangar', luz='interiorDia', fx=['av0'], cena='CEN-54 · C07 · E11 → piscada',
      acoes=[dict(M, x=0, z=-2.2, exp='descolado', pose='segurando', prop='garfo'), dict(p='michel', kw=7, exp='piscada')],
      cam=dict(p=[.35, 1.75, .3, .2, 1.72, -.1], l=[0, 1.65, -2.2], c='pico'))
# ---------------- Bloco 2: quem era (palco, CEN-55) ----------------
plano(8, env='palco', luz='interior', fx=['palco0'], trans='fusao', cena='FUS · CEN-55 · C01 · E03 · M11',
      acoes=[dict(M, x=0, z=-1.2, exp='feliz', pose='comemora')],
      g=PLAT, cam=dict(p=[0, 2.6, 10, 0, 2.2, 7.4], l=[0, 1.6, -1.2], c='pico'))
plano(14, env='palco', luz='interior', fx=['palco0'], cena='CEN-55 · C05 · E16 · M11',
      acoes=[dict(M, x=0, z=-1.2, exp='feliz', pose='acenando')],
      g=PLAT, cam=dict(p=[-4.5, 1.6, 3.4, 1.5, 1.6, 3.4], l=[-3, 1.2, 5, 0, 1.6, -1.2], c='pico'))
plano(20, env='palco', luz='interior', fx=['palco0', 'letreiro'], cena='CEN-55 · C01 · FX15 (V11)',
      acoes=[dict(M, x=1.6, z=-1.6, exp='deboche', pose='apontando', look=-1)],
      cam=dict(p=[0, 4.3, 8.6, 0, 4.6, 7.4], l=[0, 4.9, -4.7], c='pico'))
plano(22, env='palco', luz='interior', fx=['palco0'], cena='CEN-55 · C07 · E02 · M03',
      acoes=[dict(M, x=0, z=-1.2, exp='deboche', pose='cintura')],
      cam=dict(p=[.25, 1.75, 1.2, .1, 1.72, .8], l=[0, 1.65, -1.2], c='pico'))
# ---------------- Bloco 3: a regra (consultório, CEN-56) ----------------
plano(26, env='consultorio', luz='interiorDia', trans='chicote', cena='CHI · CEN-56 · C01 · E05 · M03',
      acoes=[dict(D, x=-.2, z=-1.4, exp='preocupado', pose='apontando', look=-1)],
      cam=dict(p=[.6, 1.7, 2.6, .4, 1.7, 1.9], l=[-.9, 1.8, -2], c='pico'))
plano(31, env='consultorio', luz='interiorDia', fx=['perigo'], cena='CEN-56 · C07 · E06 · FX15 (V11)',
      acoes=[dict(D, x=-.2, z=-1.4, exp='bravo', pose='punho')],
      cam=dict(p=[.9, 1.95, 2.6, .8, 2.0, 2.1], l=[.5, 2.25, -2.4], c='pico'))
plano(33, env='consultorio', luz='interiorDia', cena='CEN-56 · C02 · E11 · E18',
      acoes=[dict(M, x=.9, z=-1.0, exp='descolado', pose='cintura'), dict(D, x=-.7, z=-1.3, exp='desconfiado', pose='cruzados', look=1)],
      cam=dict(p=[.1, 1.7, 1.6, .1, 1.8, 3.2], l=[.1, 1.5, -1.2], c='pico'))
# ---------------- Bloco 4: a explicação (dentro do estômago, CEN-57) ----------------
plano(40, env='estomago', luz='interior', fx=['fino'], trans='flash', cena='FLASH · CEN-57 · C04 · E03 · M03',
      acoes=[dict(D, x=-.8, z=-3.5, exp='feliz', pose='apontando', look=1)],
      cam=dict(p=[1.5, 5.5, 4.5, .8, 2.6, 2.2], l=[0, 2, -8, -.3, 1.4, -3.6], c='pico'))
plano(46, env='estomago', luz='interior', fx=['engrossa'], cena='CEN-57 · C01 · FX (V04) · E16',
      acoes=[dict(D, x=-1.4, z=-3.5, exp='espanto', pose='parado', look=1)],
      cam=dict(p=[0, 4, 21.5, 0, 4, 19.5], l=[0, 4, 6], c='pico'))
plano(51, env='estomago', luz='interior', fx=['grosso'], cena='CEN-57 · C07 · E03 · M03',
      acoes=[dict(D, x=0, z=-3.5, exp='feliz', pose='punho')],
      cam=dict(p=[.3, 1.75, -1.6, .2, 1.72, -2.0], l=[0, 1.6, -3.5], c='pico'))
# ---------------- Bloco 5: o método (hangar) ----------------
plano(54, env='hangar', luz='interiorDia', fx=['av3'], trans='fusao', cena='FUS · CEN-54 · C07 · E08 · M09',
      acoes=[dict(M, x=0, z=-2.2, exp='esforco', pose='segurando', prop='serra')],
      cam=dict(p=[.6, 1.8, .9, .5, 1.75, .5], l=[.2, 1.6, -2.2], c='pico'))
plano(62, env='estomago', luz='interior', fx=['cai'], cena='CEN-57 · C04 · FX (V08 → V09)',
      cam=dict(p=[0, 4.5, 2.4, 0, 3.4, 1.8], l=[0, 2, -5, 0, .8, -5], c='pico'))
# ---------------- Bloco 6: a escalada (palco) ----------------
plano(66, env='palco', luz='interior', fx=['palco0'], trans='fusao', cena='FUS · CEN-55 · C01 · E03 · M09',
      acoes=[dict(M, x=-.3, z=-1.2, exp='feliz', pose='erguendo', prop='garfo')],
      cam=dict(p=[.2, 1.9, 3.6, .1, 1.75, 2.6], l=[0, 1.3, -.8], c='pico'))
plano(70, env='palco', luz='interior', fx=['bici'], cena='CEN-55 · C07 · E02 · FX15 (V11)',
      acoes=[dict(M, x=-1.7, z=-1.9, exp='deboche', pose='apontando', look=-1)],
      cam=dict(p=[-1.6, 1.9, 4.8, -1.8, 1.9, 4.2], l=[-2.4, 1.5, .4], c='pico'))
plano(74, env='palco', luz='interior', fx=['tv'], cena='CEN-55 · C07 · E03 · FX15 (V11)',
      acoes=[dict(M, x=1.7, z=-1.9, exp='feliz', pose='cintura')],
      cam=dict(p=[1.6, 1.9, 4.8, 1.9, 1.9, 4.2], l=[2.4, 1.4, .4], c='pico'))
plano(76, env='palco', luz='interior', fx=['carrinho'], cena='CEN-55 · C05 · E16 · M11',
      acoes=[dict(M, x=0, z=-1.2, exp='feliz', pose='comemora')],
      g=PLAT, cam=dict(p=[-3.5, 2.4, 7.6, 2.5, 2.4, 7.6], l=[-1.5, 1.4, 0, 1, 1.4, 0], c='pico'))
plano(79, env='palco', luz='interior', fx=['caixao'], tremor=[.75, .35], cena='CEN-55 · C02 · E04 · M11 · V08 → V09',
      acoes=[dict(M, x=-.4, z=-1.2, exp='choque', pose='encolhido'), dict(p='michel', kw=82, exp='deboche', pose='cintura')],
      g=PLAT, cam=dict(p=[.6, 2.0, 5.4, .8, 2.6, 8.2], l=[.6, 1.2, .5], c='pico'))
# ---------------- Bloco 7: o desafio (hangar) ----------------
plano(83, env='hangar', luz='interiorDia', fx=['av0'], trans='fusao', cena='FUS · CEN-54 · C04 · E15 · M03',
      acoes=[dict(M, x=1.6, z=-3.0, exp='determinado', pose='punho', look=-1)],
      cam=dict(p=[6, 4.5, 6, 3.8, 2.4, 3.2], l=[0, 1.8, -7, .8, 1.6, -4.5], c='pico'))
plano(90, env='hangar', luz='interiorDia', fx=['av0'], cena='CEN-54 · C01 · E02 · M09',
      acoes=[dict(M, x=0, z=-2.2, exp='deboche', pose='erguendo', prop='garfo')],
      cam=dict(p=[0, 1.6, 3.4, 0, 1.65, 2.4], l=[0, 1.7, -3], c='pico'))
plano(93, env='hangar', luz='interiorDia', fx=['av3'], cena='CEN-54 · C05 · E08 · M09',
      acoes=[dict(M, x=0, z=-2.2, exp='esforco', pose='segurando', prop='pedaco')],
      cam=dict(p=[-3.4, 1.7, 2.4, 2.6, 1.7, 2.4], l=[-1, 1.5, -3, .8, 1.5, -3], c='pico'))
plano(96, env='hangar', luz='interiorDia', fx=['av6'], cena='CEN-54 · C04 · FX15 (V11) · E13',
      acoes=[dict(M, x=0, z=-2.2, exp='alivio', pose='cintura')],
      cam=dict(p=[-4, 6, 6.5, -2.4, 4.2, 4.5], l=[0, 1.5, -6, 0, 1.6, -4], c='pico'))
# ---------------- Bloco 8: a escala (hangar vazio) ----------------
plano(101, env='hangar', luz='interiorDia', fx=['av8'], cena='CEN-54 · C02 · E11',
      acoes=[dict(M, x=0, z=-2.2, exp='descolado', pose='cintura')],
      cam=dict(p=[0, 1.9, 2.2, 0, 2.6, 5.6], l=[0, 1.5, -3.5], c='pico'))
plano(105, env='hangar', luz='interiorDia', fx=['peso'], tremor=[.67, .45], cena='CEN-54 · C11 · E04 · V08 → V09',
      acoes=[dict(M, x=-1.8, z=-3.0, exp='espanto', pose='parado', look=1)],
      cam=dict(p=[2.6, 1.3, 2.4, 2.8, 1.1, 1.7], l=[-.2, 1.5, -4.5], c='pico'))
# ---------------- Bloco 9: o aviso (consultório) ----------------
plano(109, env='consultorio', luz='interiorDia', trans='chicote', cena='CHI · CEN-56 · C07 · E06 · M03',
      acoes=[dict(D, x=0, z=-1.4, exp='bravo', pose='cruzados')],
      cam=dict(p=[.3, 1.75, .6, .2, 1.72, .2], l=[0, 1.65, -1.4], c='pico'))
plano(113, env='consultorio', luz='interiorDia', fx=['naoTente'], cena='CEN-56 · C11 · E06 · FX15 (V11)',
      acoes=[dict(D, x=-.4, z=-1.2, exp='bravo', pose='apontando')],
      cam=dict(p=[.6, .9, 2.4, .5, .8, 1.7], l=[.4, 2.0, -2], c='pico'))
# ---------------- Bloco 10: o fecho (a mesa no hangar vazio) ----------------
plano(117, env='hangar', luz='alvorada', fx=['banana'], trans='fusao', cena='FUS · CEN-54 · C04 · E03',
      acoes=[dict(M, x=0, z=-2.2, exp='feliz', pose='segurando', prop='garfo')],
      cam=dict(p=[-3, 4.2, 5.5, -1.4, 2.4, 3.2], l=[0, 1.4, -2.5], c='pico'))
plano(124, env='hangar', luz='alvorada', fx=['banana'], cena='CEN-54 · C07 · E14 · olhar V07',
      acoes=[dict(M, x=0, z=-2.2, exp='nervoso', pose='parado', look=1)],
      cam=dict(p=[.3, 1.75, .3, .2, 1.72, -.1], l=[0, 1.6, -2.2], c='pico'))
plano(130, env='hangar', luz='alvorada', fx=['banana'], cena='CEN-54 · C01 (banana e ovo) · FX15',
      cam=dict(p=[0, 1.85, .25, 0, 1.7, -.1], l=[0, 1.05, -1.4], c='pico'))
plano(133, env='hangar', luz='alvorada', fx=['empurra'], cena='CEN-54 · C07 · E18 → piscada · M03',
      acoes=[dict(M, x=0, z=-2.2, exp='desconfiado', pose='cruzados'), dict(p='michel', t=1.15, exp='piscada')],
      cam=dict(p=[.2, 1.65, 1.3, .15, 1.65, 1.0], l=[0, 1.45, -2.2], c='pico'))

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
