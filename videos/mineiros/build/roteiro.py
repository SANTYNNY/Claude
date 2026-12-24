#!/usr/bin/env python3
"""Roteiro de 'Os 33 mineiros' (roteiros/32-33-mineiros.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 58.04
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {40: 'pra', 45: 'pra', 84: '17,', 100: '"Estamos', 107: 'três."'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
GRUPO = [H('mario', x=-.45, z=-2.1, exp='preocupado'), H('min2', x=.6, z=-2.5, exp='preocupado'), H('min3', x=-1.45, z=-2.85, exp='tedio'), H('min4', x=1.55, z=-2.95, exp='preocupado')]
def grupo(**muda):
    g = [dict(a) for a in GRUPO]
    for a in g:
        if a['p'] in muda: a.update(muda[a['p']])
    return g
# ---------------- gancho ----------------
plano(0, env='corte', luz='dia', fx=['luzes'], cena='CEN-119 corte da terra · C04 descendo (V05) · 33 luzinhas no fundo (V11)',
      cam=dict(p=[0, 2.0, 15, .2, -10.4, 8.2], l=[0, 0, -1, .2, -12.0, 0], fov=50))
plano(9, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 abrigo · C03 recuo (V03) · E05',
      acoes=grupo(), cam=dict(p=[0, 1.35, -.2, 0, 1.5, 1.4], l=[0, 1.2, -2.5], fov=52))
plano(14, env='deserto', luz='alvorada', fx=['sai'], trans='flash', cena='CEN-114 · C02 push-in · a cápsula abre · E03 · M comemora (V04)',
      acoes=[H('mario', x=0, z=-2.45, exp='feliz', pose='comemora'), H('fam', x=-1.35, z=-1.6, exp='alivio'), H('eng', x=1.4, z=-1.7, exp='feliz', pose='acenando')],
      cam=dict(p=[.2, 1.5, 2.6, .1, 1.5, 1.4], l=[0, 1.4, -2.6], fov=52))
# ---------------- o desabamento ----------------
plano(18, env='deserto', luz='dia', fx=['limpa'], cena='CEN-114 · C20 drone · o deserto do Atacama',
      cam=dict(p=[-8, 9, 10, -5, 7, 8], l=[0, 0, -4], fov=50))
plano(20, env='mina', luz='interior', fx=['desaba'], desT=rel(26, 20) + .05, tremor=[rel(26, 20) + .05, 1.4], cena='CEN-112 túnel · C05 travelling (V17) · FX pedras e poeira (V08) · E01 → E04',
      acoes=[H('mario', x=.3, z=-1.8, exp='neutro', look=-1), H('min2', x=-.8, z=-2.7, exp='neutro'), dict(p='mario', exp='choque', look=0, kw=26), dict(p='min2', exp='espanto', kw=26)],
      cam=dict(p=[-.9, 1.5, .9, .1, 1.5, .9], l=[-.4, 1.3, -2.5, .2, 1.3, -2.5], fov=52, roll=[0, -6]))
plano(27, env='mina', luz='interior', fx=['poeira'], cena='CEN-112 · C24 por cima do ombro · o túnel bloqueado · E04',
      acoes=[H('mario', x=-.5, z=-1.2, exp='choque'), H('min2', x=.55, z=-1.6, exp='espanto')],
      cam=dict(p=[.75, 1.6, .9, .6, 1.55, .5], l=[0, 1.1, -7], fov=50))
plano(32, env='corte', luz='dia', fx=['luzes'], cena='CEN-119 · C21 grua subindo (V04) · 700 metros',
      cam=dict(p=[.2, -11.2, 8, 0, -1, 15], l=[.2, -12.8, 0, 0, -3, -1], fov=50))
# ---------------- a comida ----------------
plano(36, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C07 close · a caixinha de comida · E05',
      acoes=[H('mario', x=.35, z=-2.2, exp='preocupado', look=-1)],
      cam=dict(p=[0, 1.4, .9, -.05, 1.35, .55], l=[.05, 1.0, -1.8], fov=54))
plano(45, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C19 grua em arco · todos em volta · E05 (coro M11)',
      acoes=grupo(), cam=dict(p=[0, 1.6, 2.0, 0, 1.6, 2.0], l=[0, 1.05, -2.3], arc=[-14, 12], fov=52))
plano(50, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C07 de baixo · E15 · M apontar (V10)',
      acoes=grupo(mario=dict(exp='determinado', pose='apontando'), min2=dict(look=-1), min4=dict(look=-1, exp='desconfiado')),
      cam=dict(p=[.3, 1.15, .6, .25, 1.15, .2], l=[-.3, 1.45, -2.2], fov=54))
plano(55, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C01 push-in (V02) · a latinha de atum e a colher',
      cam=dict(p=[.25, 1.0, -.3, .1, .9, -.55], l=[-.15, .58, -1.15], fov=44))
plano(63, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C25 close · o copinho de leite e o biscoito',
      acoes=[H('min4', x=-.9, z=-2.1, exp='tedio')],
      cam=dict(p=[-.2, 1.0, -.1, -.35, .95, -.35], l=[-.62, .6, -1.15], fov=46))
# ---------------- lá em cima ----------------
plano(70, env='desertoNoite', luz='noite', fx=['limpa'], trans='fusao', cena='CEN-114 noite · C03 recuo (V03) · famílias em volta da fogueira · E05',
      acoes=[H('fam', x=-1.55, z=-2.0, exp='preocupado'), H('fam2', x=-.75, z=-2.5, exp='preocupado'), H('fam3', x=-2.35, z=-2.6, exp='preocupado'), H('eng', x=1.25, z=-1.9, exp='preocupado')],
      cam=dict(p=[-.4, 1.4, 1.0, -.4, 1.75, 2.8], l=[-.5, 1.1, -2.6], fov=52))
# ---------------- a sonda ----------------
plano(80, env='abrigo', luz='interior', fx=['limpa'], cena='CEN-113 · C02 push-in · E17 cansaço',
      acoes=grupo(mario=dict(exp='sono'), min2=dict(exp='sono'), min3=dict(exp='sono'), min4=dict(exp='tedio')),
      cam=dict(p=[0, 1.45, 1.6, 0, 1.4, .8], l=[0, 1.2, -2.4], fov=52))
plano(85, env='abrigo', luz='interior', fx=['broca'], brocaT=rel(87, 85), tremor=[rel(87, 85) + .1, .8], cena='CEN-113 · C11 chegada (V04) · a broca fura o teto (V08) · FX faíscas · E16',
      acoes=grupo(mario=dict(exp='sono'), min2=dict(exp='sono'), min3=dict(exp='sono')) + [dict(p='mario', exp='espanto', kw=87), dict(p='min2', exp='choque', kw=87), dict(p='min3', exp='espanto', kw=87), dict(p='min4', exp='choque', kw=87)],
      cam=dict(p=[-.7, 1.4, 1.5, -.55, 1.45, 1.0], l=[.4, 1.8, -2.2], fov=54))
plano(92, env='corte', luz='dia', fx=['bilheteSobe'], cena='CEN-119 · C21 grua acompanhando (V05) · o bilhete sobe preso na sonda',
      cam=dict(p=[1.0, -11.6, 4.2, 1.0, -.2, 5.0], l=[1.2, -12.4, 0, 1.2, -.6, 0], fov=48))
plano(100, env='deserto', luz='dia', fx=['bilhete'], cena='CEN-114 · C07 close · E13 · o papel dobrado (sem letra)',
      acoes=[H('eng', x=.3, z=-1.8, exp='alivio', pose='mostrando'), H('fam', x=-1.0, z=-2.3, exp='alivio'), H('fam2', x=1.45, z=-2.5, exp='feliz')],
      cam=dict(p=[.35, 1.6, .9, .3, 1.55, .45], l=[.3, 1.35, -1.8], fov=50))
plano(108, env='deserto', luz='dia', fx=['festa'], cena='CEN-114 · C21 grua (V04) · a festa · E03 (coro M11) · FX confete',
      acoes=[H('eng', x=.2, z=-1.9, exp='feliz', pose='comemora'), H('fam', x=-1.1, z=-2.2, exp='feliz', pose='comemora'), H('fam2', x=1.2, z=-2.4, exp='feliz', pose='acenando'), H('fam3', x=-2.0, z=-2.7, exp='feliz', pose='comemora')],
      cam=dict(p=[0, 1.2, 1.8, 0, 3.2, 3.8], l=[0, 1.2, -2.6], fov=52))
# ---------------- o resgate ----------------
plano(112, env='desertoNoite', luz='noite', fx=['capsulaDesce'], trans='flash', cena='CEN-114 noite · C04 descendo (V05) · a cápsula entra no buraco',
      acoes=[H('eng', x=1.7, z=-1.6, exp='determinado', look=-1)],
      cam=dict(p=[-1.6, 3.4, 2.2, -1.3, 2.0, 1.7], l=[0, 2.2, -3.2, 0, .7, -3.2], fov=50))
plano(118, env='corte', luz='dia', fx=['capsulaCorte'], cena='CEN-119 · C02 push-in lento · a cápsula sobe e desce · as luzinhas vão sumindo do fundo',
      cam=dict(p=[-.4, -6.2, 15, -.5, -6.4, 13.5], l=[-.4, -6.6, 0], fov=58))
plano(125, env='desertoNoite', luz='noite', fx=['sai'], cena='CEN-114 noite · C22 vertigem · E11 (óculos escuros) · M acenar (V10)',
      acoes=[H('mario', x=0, z=-2.45, exp='descolado', pose='acenando'), H('fam', x=-1.25, z=-1.7, exp='alivio', pose='comemora')],
      cam=dict(p=[.1, 1.5, 1.8, 0, 1.45, -.4], l=[0, 1.5, -2.45], fov=[30, 58]))
plano(134, env='desertoNoite', luz='noite', fx=['festa'], cena='CEN-114 noite · C20 drone subindo (V03) · o acampamento sob as estrelas',
      acoes=[H('mario', x=0, z=-2.45, exp='feliz', pose='comemora'), H('fam', x=-1.25, z=-1.7, exp='feliz', pose='comemora'), H('eng', x=1.3, z=-1.8, exp='feliz', pose='acenando')],
      cam=dict(p=[0, 2.0, 2.6, 0, 11, 9], l=[0, .8, -3, 0, 2, -14], fov=52))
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
