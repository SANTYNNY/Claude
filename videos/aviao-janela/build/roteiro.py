#!/usr/bin/env python3
"""Roteiro de 'O furinho na janela do avião' (roteiros/28-furinho-na-janela-do-aviao.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 40.12
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {35: 'pra', 46: 'pra', 74: 'pro', 75: '', 81: 'todo o', 104: 'de'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
LIA = dict(x=-1.25, y=-.42, z=-.88)          # sentada na janela (poltrona da frente esconde as pernas)
def lia(**k): return H('lia', **dict(LIA, **k))
# ---------------- gancho ----------------
plano(0, env='cabine', luz='interiorDia', fx=['furoBrilha'], cena='CEN-103 · C24 por cima do ombro · Lia olha a janela · E18',
      acoes=[lia(exp='desconfiado', look=-1), H('pas1', x=1.2, y=-.42, z=-1.8, exp='tedio')],
      cam=dict(p=[-.55, 1.4, -2.6, -.75, 1.4, -2.35], l=[-1.5, 1.15, -.6], fov=52))
plano(4, env='cabine', luz='interiorDia', fx=['furoBrilha'], cena='CEN-103 · C25 close de lente aberta · o furinho brilha (V11) · C02 push-in (V02)',
      cam=dict(p=[-.8, 1.3, -.7, -1.25, 1.18, -.78], l=[-1.85, 1.1, -.8], fov=48))
plano(8, env='cabine', luz='interiorDia', fx=['furoBrilha'], cena='CEN-103 · C07 close · E18 → E04 · pulo pra trás (V04)',
      acoes=[lia(exp='desconfiado', look=-1)],
      cam=dict(p=[-.8, 1.35, -2.2, -.85, 1.35, -1.95], l=[-1.3, 1.2, -.8], fov=50))
plano(12, env='cabine', luz='interiorDia', fx=['furoBrilha'], cena='CEN-103 · C21 holandesa · E04 · pulo pra trás (V04)',
      acoes=[lia(exp='neutro', look=-1), dict(p='lia', exp='choque', look=0, kw=19), dict(p='lia', x=-.8, y=-.3, kw=19)],
      cam=dict(p=[-.3, 1.5, -2.3, -.25, 1.5, -2.1], l=[-1.2, 1.15, -.8], fov=54, roll=[0, 5]))
# ---------------- o problema ----------------
plano(21, env='ceuAv', luz='dia', fx=['limpa'], cena='CEN-120 · C20 drone (V03) · o avião entre as nuvens',
      cam=dict(p=[24, 7, 26, 18, 4, 21], l=[0, 0, 0, 1, .2, 0], fov=46))
plano(30, env='cabine', luz='interiorDia', fx=['limpa'], cena='CEN-103 · C05 travelling pelo corredor (V17) · comissário passa · E03',
      acoes=[lia(exp='feliz'), H('pas1', x=1.2, y=-.42, z=-1.8, exp='feliz'), H('pas2', x=-1.2, y=-.42, z=-2.9, exp='neutro'), H('comis', x=0, z=-1.4, exp='feliz', pose='acenando')],
      cam=dict(p=[.35, 1.55, -4.6, -.25, 1.55, -4.3], l=[0, 1.1, -.5, -.3, 1.1, -.5], fov=52))
plano(38, env='corteJan', luz='interiorDia', fx=['empurra'], cena='CEN-104 · C11 chegada (V04) · setas vermelhas empurrando a janela',
      cam=dict(p=[5.44, 1.7, 5.78, 4.08, 1.19, 4.42], l=[0, 0, 0], fov=42))
plano(48, env='corteJan', luz='interiorDia', fx=['empurra'], tremor=[.2, 1.2], cena='CEN-104 · C02 push-in (V02) · a janela treme com a força',
      cam=dict(p=[-3.46, 0.68, 3.74, -2.95, 0.51, 2.89], l=[-.2, 0, 0], fov=42))
# ---------------- a solução ----------------
plano(52, env='corteJan', luz='interiorDia', fx=['leque'], cena='CEN-104 · C19 grua em arco · as três camadas se separam (V11)',
      cam=dict(p=[4.42, 1.53, 4.42, 4.42, 1.53, 4.42], l=[0, 0, 0], arc=[-20, 15], fov=42))
plano(59, env='corteJan', luz='interiorDia', fx=['furo'], cena='CEN-104 · C25 close · o furinho na camada do meio brilha',
      cam=dict(p=[1.63, -0.21, 1.87, 1.29, -0.38, 1.36], l=[-.14, -.55, 0], fov=42))
plano(66, env='corteJan', luz='interiorDia', fx=['fluxo'], cena='CEN-104 · C17 · o ar passa pelo furinho de um lado pro outro (V05)',
      cam=dict(p=[-3.05, 0.52, 3.74, -2.37, 0.34, 3.4], l=[-.1, -.25, 0], fov=42))
plano(77, env='corteJan', luz='interiorDia', fx=['esforco'], cena='CEN-104 · C07 · a camada de fora fica vermelha de esforço',
      cam=dict(p=[-2.51, 1.02, 4.08, -2.17, 0.85, 3.4], l=[-.3, 0, 0], fov=42))
plano(83, env='corteJan', luz='interiorDia', fx=['esforco'], cena='CEN-104 · C19 grua em arco · só a camada de fora segura (E08 nas setas)',
      cam=dict(p=[-2.2, 2.2, 4.4, -1.6, 1.7, 3.7], l=[-.3, 0, 0], fov=42))
plano(89, env='corteJan', luz='interiorDia', fx=['descansa'], cena='CEN-104 · C02 push-in lento · a do meio fica calma, azul (reserva)',
      cam=dict(p=[1.47, 1.53, 4.08, 1.12, 1.19, 3.23], l=[-.15, 0, 0], fov=42))
plano(96, env='corteJan', luz='interiorDia', fx=['racha'], rachaT=rel(100, 96), tremor=[rel(100, 96), .7], cena='CEN-104 · C11 · a camada de fora racha (V08)',
      cam=dict(p=[-2.66, 0.51, 3.06, -2.32, 0.42, 2.55], l=[-.45, 0, 0], fov=42))
plano(101, env='corteJan', luz='interiorDia', fx=['assume'], cena='CEN-104 · C02 push-in · a do meio assume (V09)',
      cam=dict(p=[2.86, 0.85, 3.06, 2.18, 0.68, 2.38], l=[-.2, 0, 0], fov=42))
# ---------------- o brinde ----------------
plano(103, env='corteJan', luz='interiorDia', fx=['vaporCorte'], cena='CEN-104 · C17 · o vapor sai pelo furinho',
      cam=dict(p=[-2.71, 0.01, 2.72, -2.37, -0.16, 2.21], l=[-.1, -.5, 0], fov=42))
plano(112, env='cabine', luz='interiorDia', fx=['vapor'], cena='CEN-103 · C25 close · a névoa some e a janela fica limpa · FX gotas (V05)',
      cam=dict(p=[-.75, 1.3, -.72, -1.05, 1.3, -.78], l=[-1.85, 1.25, -.8], fov=50))
plano(117, env='cabine', luz='interiorDia', fx=['gelo'], cena='CEN-103 · C07 · gelo só na borda de fora, o meio limpinho · Lia E03',
      acoes=[lia(exp='feliz', look=-1)],
      cam=dict(p=[-.6, 1.35, -2.4, -.75, 1.35, -2.15], l=[-1.45, 1.15, -.7], fov=50))
plano(120, env='cabine', luz='interiorDia', fx=['limpa'], cena='CEN-103 · C03 recuo (V03) · Lia relaxa olhando as nuvens · E13',
      acoes=[lia(exp='alivio', look=-1), H('pas1', x=1.2, y=-.42, z=-1.8, exp='sono')],
      cam=dict(p=[-.7, 1.4, -2.0, -.3, 1.6, -2.9], l=[-1.25, 1.1, -.8], fov=50))
plano(123, env='ceuTarde', luz='alvorada', fx=['limpa'], trans='fusao', cena='CEN-120 pôr do sol · C20 drone (V03) · o avião segue viagem',
      cam=dict(p=[-14, 3, 26, -20, 6, 34], l=[-3, -1, 0], fov=46))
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
