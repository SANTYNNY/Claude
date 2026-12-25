#!/usr/bin/env python3
"""Roteiro de 'O homem que desconfiou do computador' (roteiros/43-petrov.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 60.37
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {9: '1983.', 13: 'O', 14: 'Stanislav', 15: '', 16: 'estava', 60: 'contra-ataque.', 61: '', 83: 'mísseis,'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def st(**k): return H('stan', **dict(dict(x=0, z=-1.4, exp='desconfiado', pose='cruzados'), **k))
OPS = [H('op1', x=-2.4, z=-2.7, exp='neutro', look=-1), H('op2', x=2.4, z=-2.7, exp='neutro', look=1)]
plano(0, env='espaco', luz='noite', fx=['limpa'], cena='CEN-143 Terra vista do espaço · C20 drone (V03) · um satélite passa sobre a Terra',
      cam=dict(p=[3, 2.6, 4, 4.5, 4.5, 7], l=[.8, 1.2, -1, .5, 0, -3], fov=50))
plano(5, env='alerta', luz='noite', fx=['calmo'], n=1, cena='CEN-142 sala de alerta · C07 · Stanislav de braços cruzados olha a tela · E18',
      acoes=[st(x=.3, z=-2.0, look=-1)], cam=dict(p=[1.4, 1.6, 0, 1.3, 1.58, -.3], l=[0, 1.7, -4], fov=50))
plano(9, env='alerta', luz='noite', fx=['calmo'], cena='CEN-142 · C05 travelling (V17) · 1983, a sala azul e calma, de madrugada',
      cam=dict(p=[-3, 2.4, 2.6, 2, 2.4, 2.6], l=[-1, 2.0, -5, 1, 2.0, -5], fov=56))
plano(10, env='espaco', luz='noite', fx=['limpa'], cena='CEN-143 · C05 · a Guerra Fria: a Terra dividida em silêncio',
      cam=dict(p=[-5, 1, 8, -2, 1.5, 8], l=[0, -4, -4], fov=50))
plano(13, env='alerta', luz='noite', fx=['calmo'], cena='CEN-142 · C05 travelling · Stanislav de plantão, com café · E09',
      acoes=[st(x=-.5, z=-.9, exp='tedio', pose='cruzados', look=1)], cam=dict(p=[-1.6, 1.5, 1.0, -.6, 1.5, 1.2], l=[-.5, 1.3, -.9], fov=50))
plano(19, env='alerta', luz='noite', fx=['calmo'], cena='CEN-142 · C19 grua em arco (V03) · a sala de alerta, operadores de fones',
      acoes=[st(x=0, z=-1.6, exp='tedio', pose='parado', look=-1)] + OPS, cam=dict(p=[0, 3.0, 3.6, 0, 3.0, 3.6], l=[0, 1.4, -2.5], arc=[-25, 20], fov=56))
plano(25, env='espaco', luz='noite', fx=['limpa'], cena='CEN-143 · C25 close · vigiando os satélites',
      cam=dict(p=[3.6, 2.4, 2.2, 3.3, 2.3, 1.8], l=[1.3, 1.4, -1], fov=46))
plano(28, env='alerta', luz='noite', fx=['alarme'], alT=rel(31, 28), cena='CEN-142 · C16 lente aberta · a sirene toca, a luz vira vermelha, todos pulam (V08) · E04 coro · FX alarme', tremor=[rel(31, 28), .5],
      acoes=[st(x=0, z=-1.6, exp='tedio', pose='parado', look=-1), H('op1', x=-2.4, z=-2.7, exp='neutro', look=-1), H('op2', x=2.4, z=-2.7, exp='neutro', look=1), dict(p='stan', exp='choque', pose='encolhido', kw=31), dict(p='op1', exp='choque', kw=31), dict(p='op2', exp='choque', kw=31)],
      cam=dict(p=[0, .9, 1.8, 0, .9, 1.5], l=[0, 1.6, -3], fov=64))
plano(33, env='alerta', luz='noite', fx=['contagem'], al=1, n0=0, n1=0, cena='CEN-142 · C02 push-in (V04) · a tela pisca vermelho',
      cam=dict(p=[0, 2.4, -1.5, 0, 2.4, -3.0], l=[0, 2.4, -6], fov=50))
plano(37, env='alerta', luz='noite', fx=['contagem'], al=1, n0=0, n1=1, nt=[.15], cena='CEN-142 · C07 · um míssil na tela: um ponto e uma seta surgem (V11)',
      acoes=[st(x=-.8, z=-2.6, exp='choque', pose='parado', look=-1)], cam=dict(p=[1.2, 1.9, -.4, 1.1, 1.9, -.7], l=[-.3, 2.2, -5.9], fov=52))
plano(43, env='alerta', luz='noite', fx=['contagem'], al=1, n0=1, n1=5, nt=[rel(44, 43), rel(45, 43), rel(46, 43) - .15, rel(46, 43)], cena='CEN-142 · C02 push-in · dois, três, cinco pontinhos (V11)',
      cam=dict(p=[.3, 2.4, -2.0, .2, 2.4, -3.3], l=[0, 2.4, -6], fov=50))
plano(47, env='alerta', luz='noite', fx=['telefone'], n=5, al=1, cena='CEN-142 · C07 · a ordem era avisar os chefes · E14',
      acoes=[st(x=-.3, z=-.9, exp='nervoso', pose='parado', look=1)], cam=dict(p=[.9, 1.5, .9, .85, 1.48, .6], l=[0, 1.3, -.8], fov=48))
plano(54, env='alerta', luz='noite', fx=['telefone'], n=5, al=1, cena='CEN-142 · C25 close (V07) · o telefone vermelho na mesa',
      cam=dict(p=[1.3, 1.5, .9, 1.2, 1.45, .7], l=[.35, .9, -.5], fov=36, foco=[1.6, 1.5]))
plano(62, env='espaco', luz='noite', fx=['limpa'], cena='CEN-143 · C02 push-in · o mundo inteiro em jogo',
      cam=dict(p=[0, 3, 12, 0, 2, 9], l=[0, -6, -4], fov=50))
plano(65, env='alerta', luz='noite', fx=['contagem'], al=1, n0=5, n1=5, cena='CEN-142 · C19 grua em arco · gota de suor, poucos minutos · E14',
      acoes=[st(x=0, z=-1.4, exp='nervoso', pose='parado', look=-1)], cam=dict(p=[0, 1.6, .2, 0, 1.6, .2], l=[0, 1.5, -1.4], arc=[-35, 30], fov=48))
plano(69, env='alerta', luz='noite', fx=['contagem'], al=1, n0=5, n1=5, cena='CEN-142 · C24 por cima do ombro (V07) · alguma coisa não batia · E18',
      acoes=[st(x=-.4, z=-1.6, exp='desconfiado', look=-1)], cam=dict(p=[.1, 1.75, -.6, .05, 1.72, -.8], l=[-.3, 2.2, -5.9], fov=54))
plano(74, env='alerta', luz='noite', fx=['contagem'], al=1, n0=5, n1=60, nt=[i * .04 + .3 for i in range(55)], cena='CEN-142 · C02 · se fosse de verdade: centenas de setas na tela (V11)',
      cam=dict(p=[0, 2.4, -1.8, 0, 2.4, -2.6], l=[0, 2.4, -6], fov=52))
plano(84, env='alerta', luz='noite', fx=['contagem'], al=1, n0=5, n1=5, cena='CEN-142 · C07 · não cinco · E18',
      acoes=[st(x=.5, z=-2.4, exp='desconfiado', pose='cruzados', look=-1)], cam=dict(p=[-1.0, 1.7, -.4, -.9, 1.68, -.7], l=[.3, 2.0, -5], fov=52))
plano(86, env='alerta', luz='noite', fx=['contagem'], al=1, n0=5, n1=5, cena='CEN-142 · C25 close · o monitor do radar do chão: vazio, sem nada',
      cam=dict(p=[.45, 1.3, -2.85, .42, 1.28, -3.0], l=[.4, 1.12, -3.85], fov=40, foco=[.8, .75]))
plano(94, env='alerta', luz='noite', fx=['telefone'], pega=1, pegaT=rel(96, 94), n=5, al=1, cena='CEN-142 · C11 · ele pega o telefone (V04)',
      acoes=[st(x=-.1, z=-.95, exp='determinado', pose='parado', look=1)], cam=dict(p=[1.4, 1.5, 1.5, 1.3, 1.48, 1.2], l=[.1, 1.2, -.7], fov=50))
plano(100, env='alerta', luz='noite', fx=['telefone'], n=5, al=1, cena='CEN-142 · C25 close · "é defeito do sistema", firme · E15',
      acoes=[st(x=-.1, z=-.95, exp='determinado', pose='celular', look=1)], cam=dict(p=[.45, 1.65, .25, .42, 1.62, .05], l=[-.1, 1.5, -.95], fov=44))
plano(105, env='alerta', luz='noite', fx=['espera'], n=5, al=1, cena='CEN-142 · C02 push-in lento (V05) · e esperou: o relógio sem números',
      cam=dict(p=[2.6, 2.8, -2.3, 3.2, 2.95, -2.6], l=[4.88, 3.2, -3], fov=46))
plano(107, env='alerta', luz='noite', fx=['espera'], n=5, al=1, cena='CEN-142 · C02 · um minuto, dez, vinte: todos esperando (V05) · E14',
      acoes=[st(x=0, z=-1.6, exp='nervoso', pose='parado', look=-1), H('op1', x=-2.4, z=-2.7, exp='nervoso', look=-1), H('op2', x=2.4, z=-2.7, exp='nervoso', look=1)], cam=dict(p=[0, 2.0, 3.2, 0, 1.8, 2.2], l=[0, 1.4, -2.5], fov=56))
plano(111, env='alerta', luz='noite', fx=['alivio'], n=0, cena='CEN-142 · C07 · nada caiu: a sala volta ao azul · E13',
      acoes=[st(x=0, z=-1.6, exp='alivio', pose='parado', look=-1), H('op1', x=-2.4, z=-2.7, exp='alivio', look=-1), H('op2', x=2.4, z=-2.7, exp='alivio', look=1)], cam=dict(p=[-1.2, 1.6, 1.6, -1.0, 1.55, 1.3], l=[0, 1.3, -2], fov=52))
plano(113, env='alerta', luz='noite', fx=['alivio'], n=0, cena='CEN-142 · C25 close · ele estava certo · E03',
      acoes=[st(x=0, z=-1.6, exp='feliz', pose='punho', look=1)], cam=dict(p=[.4, 1.7, -.4, .38, 1.68, -.6], l=[0, 1.55, -1.6], fov=44))
plano(116, env='espaco', luz='noite', fx=['reflexo'], cena='CEN-143 · C21 grua · o sol bate nas nuvens e o brilho engana o satélite (FX reflexo, V11)',
      cam=dict(p=[2.0, .6, 3.2, 2.4, 1.2, 3.8], l=[0, 0, -1.6], fov=52, roll=[0, -8]))
plano(122, env='espaco', luz='noite', fx=['reflexo'], cena='CEN-143 · C25 close · enganando os satélites',
      cam=dict(p=[3.4, 2.4, 2.0, 3.2, 2.3, 1.7], l=[1.3, 1.3, -1], fov=46))
plano(125, env='alerta', luz='noite', fx=['alivio'], n=0, cena='CEN-142 · C03 recuo (V03) · um homem, uma decisão · E13',
      acoes=[st(x=-.3, z=-.9, exp='alivio', pose='parado', look=1)], cam=dict(p=[.5, 1.5, .8, 1.5, 2.6, 3.2], l=[-.3, 1.3, -.9], fov=50))
plano(129, env='espaco', luz='noite', fx=['limpa'], cena='CEN-143 · C20 drone recuando (V05) · e o mundo nem ficou sabendo',
      cam=dict(p=[1.5, 1.6, 1.5, 6, 6, 18], l=[.8, .8, -1, 0, -6, -4], fov=50))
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
