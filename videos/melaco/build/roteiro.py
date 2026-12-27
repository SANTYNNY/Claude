#!/usr/bin/env python3
"""Roteiro de 'A onda de melaço' (roteiros/50-onda-de-melaco.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra na narração (faster-whisper, build/palavras.json).
Cada plano cita CEN (05) · C (04-câmera) · V (09-curvas) · E (03) · M (04-movimentos/10-acoes) · FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 53.89
TXT = {44: 'problema?'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C03': 'V03', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C08': 'V02', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)
H = lambda p, **k: dict(dict(p=p, vis=True), **k)
INV, VER, TRI = 'inverno', 'verao', 'tribunal'
LIA = (-17.65, -8.45)

# ---------------- gancho ----------------
plano(0, env='bairro', luz=INV, fx=['limpa'], cena='CEN-159 · C16 lente aberta baixa no paralelepípedo molhado, avança (V02) · rua calma, vizinhos passam (M02, V05)',
      g={'morador': [[-5, 1.2], [-9, 2.8], [-3, -2.2], [-12, 3.6]]}, gm={'morador': [1.6, 0]},
      cam=dict(recuo=1.0, p=[1.5, .32, 4.2, -.5, .36, 3.0], l=[-10, 2.2, -2.5], fov=72, u1=.8))
plano(2, env='bairro', luz=INV, fx=['limpa'], cena='CEN-159 · C29 voo contínuo (sem corte visível): continua o plano 0 da rua, sobe por trás dos vizinhos e revela o bairro, o trilho elevado e o tanque (V05)',
      g={'morador': [[-2, 1.2], [-6, 2.8], [0, -2.2], [-9, 3.6]]}, gm={'morador': [1.6, 0]},
      cam=dict(p=[-.46, .359, 3.024], l=[-10, 2.2, -2.5], caminho=[[-.46, .359, 3.024], [.6, 1.4, 4.6], [3, 5, 8], [6, 11, 10.5], [5, 18, 12]],
               olhar=[[-10, 2.2, -2.5], [-10, 2.6, -5], [-11, 3, -9], [-13, 4, -13]], fovs=[72, 62, 52], c='V05'))
plano(7, env='bairro', luz=INV, fx=['ondaFundo'], ox0=-36, ox1=-15, cena='CEN-159 · C11 reação (V04) · Nico vira e congela: a onda marrom enche o fundo; no "melaço" leva as mãos à cabeça · E01 → E04 → E21 · M39 · FX48',
      acoes=[H('nico', x=8.6, z=1.2, s=.86, exp='neutro', look=-1), dict(p='nico', kw=9, exp='choque', pose='encolhido'), dict(p='nico', kw=11, exp='desesperado', pose='desesperado')],
      cam=dict(p=[13.2, 1.45, 3.4, 12.5, 1.5, 3.0], l=[3, 2.6, -.6], fov=50))
plano(12, env='bairro', luz=INV, fx=['colher'], cena='CEN-159 · C25 close de lente, câmera lenta (C13, V06) · colherada: o fio dourado escorre · FX50', foco=.8,
      cam=dict(p=[10.9, 1.58, 6.25, 10.8, 1.55, 6.0], l=[10.4, 1.25, 5.0], fov=38, foco=1.2, ab=1.6))
# ---------------- o tanque ----------------
plano(21, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C20 drone que mergulha no bairro do porto (V05)',
      cam=dict(p=[30, 26, 24, 16, 15, 12], l=[-8, 2, -10, -9, 4, -10], fov=50, u0=.15))
plano(26, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C16/C27 contra-plongée com o céu atrás (V02, u0 .3) · o tanque gigante',
      cam=dict(p=[-11.6, .3, -4.4, -12.4, .32, -4.9], l=[-18, 10.5, -17], fov=72, u0=.3))
plano(30, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C20 drone sobe ao lado do tanque até o topo, a cidade embaixo (V05, u0 .35)',
      cam=dict(p=[-6.5, 2.5, -3.2, -6.0, 18.5, -1.0], l=[-18, 7, -17, -18, 16, -17], fov=50, u0=.35))
plano(35, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C22 vertigem (V02) · Bruno minúsculo ao pé do tanque · E16',
      acoes=[H('bruno', x=-14.2, z=-8.0, exp='espanto', look=-1)],
      cam=dict(p=[-11.6, 1.3, -1.0, -13.4, 1.35, -5.2], l=[-14.4, 3.4, -9.0], fov=[28, 56]))
plano(39, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C05 travelling lateral (V17) · a escala: carroças, Pipa, vizinhos e o tanque atrás',
      acoes=[H('pipa', x=8.6, z=2.6, s=1.5, exp='neutro')], g={'morador': [[-2, 1.0], [3, 3.4], [5, -2.4]]}, gm={'morador': [1.2, 0]},
      cam=dict(recuo=1.0, p=[-3, 2.4, 5.0, 5, 2.4, 5.0], l=[-9, 4.6, -10, -1, 4.6, -10], fov=56))
# ---------------- o problema ----------------
plano(43, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C25 close (V04) · Dona Lia olha para cima, desconfiada · E18',
      acoes=[H('lia', x=LIA[0], z=LIA[1], exp='desconfiado', look=1)],
      cam=dict(recuo=1.8, p=[-17.1, 1.72, -6.3, -17.2, 1.72, -6.6], l=[-17.65, 1.62, -8.45], fov=44))
plano(45, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C07 inserto, push-in (V07) · fios brilhantes escorrendo entre os rebites · FX50',
      cam=dict(p=[-15.0, 7.6, -5.0, -15.6, 7.8, -5.9], l=[-18, 7.6, -9], fov=40))
plano(52, env='bairro', luz=INV, fx=['balde'], cena='CEN-159 · C17 primeiro plano desfocado (V07) · Lia enche o balde na goteira, Nico lambe o dedo · E03 · M20 (comendo)',
      acoes=[H('lia', x=LIA[0], z=LIA[1], exp='feliz', pose='segurando', prop='balde', look=1), H('nico', x=-15.75, z=-6.75, s=.86, exp='feliz', look=-1), dict(p='nico', kw=55, pose='comendo', prop='nada')],
      cam=dict(p=[-15.5, 1.4, -5.5, -15.7, 1.38, -5.8], l=[-17.4, 1.05, -8.5], fov=50, foco=3.4, ab=1.6))
plano(60, env='bairro', luz=INV, fx=['escorre'], cena='CEN-159 · C02 push-in (V04) · Seu Otávio aparece (V11) com o pincel, sorriso falso · E02',
      acoes=[H('otavio', x=-16.6, z=-8.6, exp='deboche', pose='segurando', prop='pincel', look=1, t=.15)],
      cam=dict(p=[-15.3, 1.7, -5.2, -15.7, 1.68, -6.1], l=[-16.6, 1.45, -8.6], fov=46))
plano(65, env='bairro', luz=INV, fx=['pinta'], p0=.15, pd=.12, cena='CEN-159 · C05 travelling (V17) · ele pinta o escorrido de marrom (M30 pintando, V06); Lia de braços cruzados · E02 · E18',
      acoes=[H('otavio', x=-16.4, z=-8.7, exp='deboche', pose='pintando', prop='pincel', look=1, vx=.9), H('lia', x=-18.5, z=-8.2, exp='desconfiado', pose='cruzados', look=1)],
      cam=dict(p=[-17.6, 1.6, -5.0, -15.8, 1.6, -5.0], l=[-17.2, 1.4, -9.2, -15.4, 1.4, -9.2], fov=54))
plano(70, env='bairro', luz=INV, fx=['pintado'], cena='CEN-159 · C25 close de lente aberta (V04) · "pra ninguém ver": Otávio pisca para a câmera · E02',
      acoes=[H('otavio', x=-14.9, z=-8.8, exp='deboche', pose='segurando', prop='pincel', look=0)],
      cam=dict(recuo=1.5, p=[-14.75, 1.72, -7.55, -14.8, 1.71, -7.75], l=[-14.9, 1.66, -8.8], fov=62))
# ---------------- o estouro ----------------
plano(73, env='bairro', luz=INV, fx=['limpa'], marrom=True, trans='flash', cena='CEN-159 · C03 órbita (V03, u0 .3 u1 .8) · manhã fria de janeiro: Bruno sentado num banco, encolhido de frio, sol baixo, poças · E01 · M32',
      acoes=[H('bruno', x=-12.4, z=-3.0, exp='neutro', pose='sentado', assento='banco', look=-1)],
      cam=dict(p=[-10.6, 1.55, .4], l=[-12.6, 1.7, -3.0], arc=[-28, 14], fov=46, u0=.3, u1=.8))
plano(79, env='bairro', luz=INV, fx=['rebites'], marrom=True, r0=.08, rd=.055, tremor=[.12, .9], cena='CEN-159 · C21 holandesa + C14 tremor (V08) · os rebites estouram em fila subindo o tanque; Bruno leva as mãos à cabeça · E04 → E21 · M39 · FX49',
      acoes=[H('bruno', x=-12.6, z=-3.6, exp='choque', look=-1), dict(p='bruno', kw=80, off=.25, exp='desesperado', pose='desesperado')],
      cam=dict(p=[-11.4, .55, -1.1, -11.55, .58, -1.35], l=[-17, 7.5, -9], fov=62, roll=8))
plano(81, env='bairro', luz=INV, fx=['ondaVem'], ox0=-18, ox1=5, cena='CEN-159 · C21 holandesa baixa, de frente (V04) · a parede de melaço vem: vizinhos fogem (M27) · FX48',
      g={'morador': [[0, 1.4], [2.5, -1.6], [-2, 3.2]]}, gm={'morador': [7, .4]}, gc='V04',
      cam=dict(p=[16, .45, 1.3, 15.4, .5, 1.1], l=[0, 3.4, 0], fov=66, roll=[-5, -10]))
plano(86, env='bairro', luz=INV, fx=['ondaCorre'], ox0=-9, ox1=1, cena='CEN-159 · C05 travelling junto da onda, fugindo na frente dela (V17), as casas passando; Nico corre desesperado na frente da calda (M27, passo pela distância M40) · E21 · FX48 · FX58',
      acoes=[H('nico', x=1.2, z=1.0, s=.86, exp='desesperado', pose='correndo', look=1, vx=4.4, cv='V05')],
      cam=dict(p=[2, 1.7, 2.6, 12, 1.8, 2.2], l=[-7, 3.8, -.5, 3, 3.8, -.5], fov=60))
plano(92, env='bairro', luz=INV, fx=['ondaCorre'], ox0=-10, ox1=6, trans='chicote', cena='CEN-159 · C23 vista de cima (V02) · a rua sendo engolida pela calda a 50 km/h · FX48',
      cam=dict(p=[-6, 26, 2.5, 8, 24, 2.5], l=[-6, 0, -.6, 8, 0, -.6], fov=50))
plano(96, env='bairro', luz=INV, fx=['carVira'], ox0=-10, ox1=2.5, cv=.55, tremor=[.55, .5], cena='CEN-159 · C04 descendo (V05) · a carroça vira; Pipa, o cavalo, foge de lado (4 patas, M27); uma caixa arremessada cai e a sombra cresce no chão · E04 · FX57',
      vida=dict(queda=dict(x=10.2, z=3.6, de=6, t=.25)),
      acoes=[H('pipa', x=4.0, z=3.2, s=1.5, exp='choque', walk=True, vx=2.2)],
      cam=dict(p=[12.2, 3.6, 5.0, 12.6, 2.3, 4.7], l=[5.5, 1.4, 1.2], fov=58))
plano(100, env='bairro', luz=INV, fx=['trilhoCai'], ox0=-6, ox1=3, tc=.3, tremor=[.35, .8], cena='CEN-159 · C15 contra-plongée + C14 (V08 → V09) · o trilho elevado de ferro entorta e cai',
      cam=dict(p=[13.0, .6, 2.6, 12.7, .66, 2.4], l=[6.5, 5.2, -3.6], fov=62))
# ---------------- a cola ----------------
plano(105, env='coberto', luz=INV, fx=['engrossa'], cena='CEN-160 · C02 push-in baixo (V04) · com o frio a calda fica fosca e grossa, vapor no ar',
      cam=dict(p=[3.0, 1.0, 4.2, 1.6, .85, 2.8], l=[-5, .7, -2.5], fov=52))
plano(112, env='coberto', luz=INV, fx=['limpa'], cena='CEN-160 · C25 close (V04) · a bota de Bruno presa na calda: ele puxa e não sai, o esforço vira desespero · E08 → E21 · M (puxando)',
      acoes=[H('bruno', x=0, z=0, exp='esforco', pose='puxando', look=-1), dict(p='bruno', kw=116, exp='desesperado')],
      cam=dict(p=[.6, .95, 1.9, .5, .88, 1.5], l=[0, .8, 0], fov=60))
plano(118, env='coberto', luz=INV, fx=['limpa'], cena='CEN-160 · C04 drone sobe e se afasta devagar (V02) · a rua coberta e silenciosa; Dona Lia sentada num banco, chorando, fica pequena · E20 · M32',
      acoes=[H('lia', x=-.4, y=.45, z=-.4, exp='chorando', pose='sentado', assento='banco', look=-1)],
      cam=dict(recuo=1.0, p=[5, 3, 5.5, 7, 13, 6.5], l=[-6, .5, -4], fov=52))
# ---------------- a culpa ----------------
plano(121, env='tribunal', luz=TRI, fx=['tribunal'], trans='fusao', tremor=[.62, .35], cena='CEN-161 · C11 (V04) · o juiz bate o martelo no tempo de "culpou" (M13 golpe1, V08 → V09) · E15',
      acoes=[H('juiz', x=0, y=.95, z=-6.7, exp='determinado', pose='parado', look=0), dict(p='juiz', kw=123, off=-.317, pose='golpe1', prop='martelo', exp='bravo')],
      cam=dict(p=[1.5, 2.0, -1.6, 1.25, 2.05, -2.5], l=[0, 2.2, -6.7], fov=46))
plano(124, env='tribunal', luz=TRI, fx=['tribunal'], cena='CEN-161 · C02 push-in (V04) · Seu Otávio, triste, de ombros caídos diante da mesa, sob o cone de luz · E05 → E19 · M38 · FX60',
      acoes=[H('otavio', x=.4, z=-3.6, exp='preocupado', pose='triste', look=0), dict(p='otavio', kw=125, exp='triste')],
      cam=dict(p=[.6, 1.75, .4, .55, 1.72, -.6], l=[.4, 1.6, -3.6], fov=44))
# ---------------- fecho ----------------
plano(126, env='anos', luz=VER, fx=['limpa'], trans='flash', cena='CEN-159 décadas depois · C05 travelling (V17) · a mesma rua limpa e ensolarada; Nico adulto passa (M02) · E01',
      acoes=[H('nicoV', x=-2.4, z=1.5, exp='neutro', walk=True, vx=1.0, look=1)], g={'morador': [[-6, 3.4], [4, -2.2]]}, gm={'morador': [1, 0]},
      cam=dict(p=[-1.6, 1.9, 5.0, .4, 1.9, 5.0], l=[-2.0, 1.6, 1.5, 0, 1.6, 1.5], fov=46))
plano(131, env='anos', luz=VER, fx=['limpa'], cena='CEN-159 décadas depois · C07 push-in (V07) · ele para, cheira o ar e sorri de lado · E18 → E03',
      acoes=[H('nicoV', x=.6, z=1.5, exp='desconfiado', look=0), dict(p='nicoV', kw=135, exp='feliz')],
      cam=dict(p=[1.1, 1.75, 4.6, .95, 1.72, 3.8], l=[.6, 1.5, 1.5], fov=44))

# ---------------- tempos e legendas ----------------
ini = [0.0 if p['w0'] == 0 else round(WD[p['w0']]['s'] - .04, 3) for p in P]
fins = ini[1:] + [FIM]
ROT = []
for k, p in enumerate(P):
    t0, t1 = ini[k], fins[k]
    w1 = P[k + 1]['w0'] if k + 1 < len(P) else len(WD)
    cap, blk, bs = [], [], None
    for i in range(p['w0'], w1):
        txt = palavra(i)
        if not txt: continue
        if blk and (len(blk) == 3 or len(' '.join(blk + [txt])) > 13 or blk[-1][-1] in ',.:?'):
            cap.append([round(max(0, bs - t0), 3), ' '.join(blk)]); blk = []
        if not blk: bs = WD[i]['s']
        blk.append(txt)
    if blk: cap.append([round(max(0, bs - t0), 3), ' '.join(blk)])
    cc = next((c for c in p['cena'].replace('·', ' ').replace('/', ' ').split() if c in CAMV), None)
    if cc: p['cam'] = dict(p['cam'], c=p['cam'].get('c', CAMV[cc]))
    p['cena'] = p['cena'] + ' · ' + p['cam']['c']
    s = {k2: v for k2, v in p.items() if k2 not in ('w0',)}
    s['dur'] = round(t1 - t0, 3); s['t0'] = t0; s['cap'] = cap
    s.setdefault('acoes', [])
    for a in s['acoes']:
        if 'kw' in a: a['t'] = round(max(.01, WD[a.pop('kw')]['s'] - t0 - .02 + a.pop('off', 0)), 3)
    ROT.append(s)
(AQUI / 'roteiro.json').write_text(json.dumps(ROT, ensure_ascii=False, indent=0))
print(len(ROT), 'planos; menor', min(r['dur'] for r in ROT), 'maior', max(r['dur'] for r in ROT))
for i, r in enumerate(ROT):
    print(f"{i:2d} {r['t0']:6.2f} {r['dur']:.2f} {r['env']:9s} {r['cam']['c']} {' | '.join(c[1] for c in r['cap'])}")
