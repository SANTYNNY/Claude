#!/usr/bin/env python3
"""Roteiro de 'O Exército Fantasma' (roteiros/02-exercito-fantasma.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
W = json.loads((AQUI / 'palavras.json').read_text())
FIM = 70.84
# grafia do roteiro (o reconhecimento separou números e errou palavras)
TXT = {39: '1.100', 40: '', 103: '1.100', 104: '', 59: 'Tanques', 63: 'alto-falantes', 64: '', 140: '1996.'}

def palavra(i):
    return TXT.get(i, W[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

# tanque da Normandia em (7.6, -5.5); Teos embaixo dele quando erguido
TEOS_TQ = [[8.5, -4.7], [6.7, -6.5], [8.9, -6.6]]
CAM_TQ = dict(p=[2.6, .5, -2.2, 3.0, .55, -2.8], l=[7.6, 2.3, -5.5], c='pico')

# ---------------- Bloco 1: gancho absurdo (Normandia, CEN-37) ----------------
plano(0, env='normandia', luz='dia', cena='CEN-37 · C04 · FX15',
      cam=dict(p=[-2, 14, 14, -1, 6, 7], l=[1, 0, -8, 2, 0, -8], c='pico'))
plano(2, env='normandia', luz='dia', fx=['pedala'], cena='CEN-37 · C01 · M02 · E01',
      acoes=[dict(p='ciclista', vis=True, x=-.6, y=.22, z=-12, vz=3.2, exp='feliz', pose='dirigindo')],
      g={'ciclista': [[.7, -13.6, .22]]}, gm={'ciclista': [0, 3.2]},
      cam=dict(p=[1.2, 1.3, 1.5, 1.0, 1.35, .6], l=[0, 1.1, -10], c='pico'))
plano(6, env='normandia', luz='dia', fx=['pedala'], cena='CEN-37 · C07 · E04 → E16',
      acoes=[dict(p='ciclista', vis=True, x=-.6, y=.22, z=-4.2, exp='choque', pose='dirigindo'),
             dict(p='ciclista', kw=9, exp='espanto')],
      g={'ciclista': [[.6, -4.7, .22]]},
      cam=dict(p=[.4, 1.75, -1.4, .2, 1.75, -1.9], l=[-.2, 1.7, -4.4], c='pico'))
plano(10, env='normandia', luz='dia', fx=['erguido'], cena='CEN-37 · C15 · E11 · M11 · FX03',
      acoes=[dict(p='teo', vis=True, x=7.0, z=-4.5, exp='descolado', pose='erguendo')],
      g={'teo': TEOS_TQ}, cam=dict(CAM_TQ))
plano(15, env='normandia', luz='dia', fx=['erguido'], cena='CEN-37 · C05 · E11',
      acoes=[dict(p='teo', vis=True, x=7.0, z=-4.5, exp='descolado', pose='erguendo')],
      g={'teo': TEOS_TQ},
      cam=dict(p=[4.1, 1.5, -2.0, 4.3, 1.7, -8.8], l=[7.6, 1.9, -5.0, 7.6, 1.9, -6.0], c='pico'))
plano(19, env='normandia', luz='dia', cena='CEN-37 · C07 · E02 · M03',
      acoes=[dict(p='teo', vis=True, x=2.0, z=-4.6, exp='deboche', pose='acenando')],
      g={'ciclista': [[-1.0, -2.4, .22]]},
      cam=dict(p=[-1.6, 1.7, -.6, -1.3, 1.7, -1.1], l=[2.0, 1.55, -4.6], c='pico'))
plano(23, env='normandia', luz='dia', cena='CEN-37 · C01 · E02 · M03',
      acoes=[dict(p='teo', vis=True, x=2.0, z=-4.6, exp='deboche', pose='punho')],
      cam=dict(p=[2.0, 1.7, -1.4, 2.0, 1.7, -2.3], l=[2.0, 1.62, -4.6], c='pico'))
# ---------------- Bloco 2: a revelação (borracha) ----------------
plano(28, env='normandia', luz='dia', trans='chicote', cena='CHI · CEN-37 · C11 · E02 · M03',
      acoes=[dict(p='teo', vis=True, x=2.0, z=-4.6, exp='malicia', pose='apontando')],
      cam=dict(p=[2.6, 1.75, -2.4, 2.3, 1.72, -2.8], l=[2.0, 1.65, -4.6], c='pico'))
plano(29, env='normandia', luz='dia', fx=['murcha'], cena='CEN-37 · C07 · FX03 · V08 → V09 · E16',
      acoes=[dict(p='teo', vis=True, x=5.9, z=-3.6, exp='feliz', pose='apontando'), dict(p='teo', t=.9, exp='espanto')],
      cam=dict(p=[4.3, 1.3, -1.8, 4.7, 1.3, -2.3], l=[7.2, 1.1, -5.2], c='pico'))
# ---------------- Bloco 3: quem eram (acampamento, CEN-38) ----------------
plano(34, env='acampamento', luz='dia', cena='CEN-38 · C04 · M11 · FX15',
      acoes=[dict(p='teo', vis=True, x=-1.2, z=-1.2, exp='feliz', pose='parado', walk=True, vx=.4)],
      g={'teo': [[2.4, -6.5], [-4.2, -7.2], [6.2, -8.4], [-.8, -12.5]]}, gm={'teo': [.5, 0]},
      cam=dict(p=[0, 9, 11, 0, 3.2, 6], l=[0, .5, -8, 0, 1.2, -6], c='pico'))
plano(39, env='acampamento', luz='dia', cena='CEN-38 · C07 · FX15',
      cam=dict(p=[-3.0, 2.5, -.4, -3.5, 2.55, -1.3], l=[-4.6, 2.55, -3.6], c='pico'))
plano(42, env='acampamento', luz='dia', cena='CEN-38 · C01 · E03 · M03',
      acoes=[dict(p='teo', vis=True, x=2.55, z=-1.15, exp='feliz', pose='segurando', prop='pincel')],
      cam=dict(p=[.8, 1.6, 1.8, 1.2, 1.6, 1.1], l=[2.8, 1.4, -1.8], c='pico'))
plano(46, env='acampamento', luz='dia', cena='CEN-38 · C05 · E03 · M11',
      acoes=[dict(p='teo', vis=True, x=2.55, z=-1.15, exp='feliz', pose='segurando', prop='pincel')],
      g={'teo': [[-4.2, -.6], [-1.6, -1.0], [.2, -.2], [4.8, -.9]]},
      cam=dict(p=[-4, 1.5, 3.2, 3.4, 1.5, 3.2], l=[-4, 1.3, -1, 3.4, 1.3, -1], c='pico'))
plano(52, env='acampamento', luz='dia', cena='CEN-38 · C01 · E18 · M04 (aparece V11)',
      acoes=[dict(p='sarge', vis=True, t=.12, x=0, z=-1.4, exp='desconfiado', pose='cintura')],
      cam=dict(p=[0, 1.6, 2.2, 0, 1.6, 1.7], l=[0, 1.5, -1.4], c='pico'))
plano(54, env='acampamento', luz='dia', cena='CEN-38 · C06 · E15 · M03',
      acoes=[dict(p='teo', vis=True, x=-1.3, z=-.9, exp='determinado', pose='apontando')],
      cam=dict(p=[-.2, 1.6, 1.6, .2, 1.8, 1.4], l=[-1.3, 1.5, -.9, 2.5, 1.6, -9], c='pico'))
plano(59, env='acampamento', luz='dia', fx=['enche'], cena='CEN-38 · C07 · E08 · FX03 (V11)',
      acoes=[dict(p='teo', vis=True, x=-2.6, z=-.5, exp='esforco', pose='puxando')],
      cam=dict(p=[2.4, 1.2, 1.6, 2.0, 1.3, 1.0], l=[-.6, 1.0, -3.0], c='pico'))
# ---------------- Bloco 4: as armas falsas (caminhão de som, CEN-39) ----------------
plano(61, env='caminhao', luz='noite', fx=['som'], cena='CEN-39 · C01 · E15 · FX12',
      acoes=[dict(p='sarge', vis=True, x=-.45, y=1.0, z=.2, s=.9, exp='determinado', pose='botao')],
      cam=dict(p=[.55, 2.35, -1.0, .4, 2.25, -.5], l=[0, 1.9, 2.4], c='pico', fov=50))
plano(70, env='caminhao', luz='noite', fx=['som'], cena='CEN-39 · C04 · FX12',
      cam=dict(p=[3.4, 2.6, 10, 2.6, 2.4, 8], l=[0, 1.9, 1.6], c='pico'))
plano(73, env='caminhao', luz='noite', cena='CEN-39 · C07 · FX15',
      cam=dict(p=[.7, 2.3, -.85, .78, 2.18, -1.05], l=[.82, 2.0, -1.6], c='pico', fov=50))
plano(76, env='caminhao', luz='noite', cena='CEN-39 · C01 · E02 · M03',
      acoes=[dict(p='sarge', vis=True, x=.5, y=1.0, z=-.75, s=.9, exp='deboche', pose='segurando', prop='microfone')],
      cam=dict(p=[-.4, 2.05, 1.0, -.2, 2.0, .55], l=[.45, 1.9, -.9], c='pico', fov=50))
# ---------------- Bloco 5: o outro lado acredita (posto alemão, CEN-40) ----------------
plano(79, env='posto', luz='interiorDia', trans='flash', fx=['bino'], cena='FLA · CEN-40 · C02 (POV binóculo)',
      cam=dict(p=[.6, 2.0, 2.55, .6, 2.0, 2.65], l=[-2, -4, 70, 3, -4.5, 70], c='pico', fov=16))
plano(82, env='posto', luz='interiorDia', cena='CEN-40 · C07 · E18 → E16',
      acoes=[dict(p='vigia', vis=True, x=.2, z=1.45, exp='desconfiado', pose='segurando', prop='binoculo'),
             dict(p='vigia', kw=84, exp='espanto')],
      cam=dict(p=[-.7, 1.75, -.5, -.5, 1.72, -.1], l=[.2, 1.6, 1.45], c='pico'))
plano(85, env='posto', luz='interiorDia', cena='CEN-40 · C01 · E15 · M03',
      acoes=[dict(p='vigia', vis=True, x=-2.0, z=-2.35, exp='determinado', pose='apontando')],
      g={'vigia': [[-3.1, -2.4]]},
      cam=dict(p=[-1.0, 2.4, 1.6, -1.3, 2.15, 1.0], l=[-2.0, 1.25, -1.6], c='pico'))
plano(92, env='acampamento', luz='dia', obj={}, cena='CEN-38 · C04 · M11',
      g={'teo': [[-1.2, -1.2], [2.4, -6.5], [-4.2, -7.2], [6.2, -8.4]]},
      cam=dict(p=[0, 2.2, 5, 0, 12, 15], l=[0, 1, -6], c='pico'))
# ---------------- Bloco 6: o Reno (CEN-41) ----------------
plano(97, env='reno', luz='noite', cena='CEN-41 · C04 · FX15',
      cam=dict(p=[-7, 7, 12, -3, 4.5, 9], l=[0, 0, -30, 2, 0, -30], c='pico'))
plano(103, env='reno', luz='noite', fx=['conta30k'], cena='CEN-41 · C01 · FX15 (V11)',
      g={'teo': [[-3.2, 1.0], [3.4, 1.2]]},
      cam=dict(p=[0, 2.4, 8.2, 0, 2.5, 6.8], l=[0, 2.3, 2], c='pico'))
plano(110, env='reno', luz='noite', cena='CEN-41 · C05 · E18',
      acoes=[dict(p='vigia', vis=True, x=1.2, y=-.1, z=-67, exp='desconfiado', pose='segurando', prop='binoculo')],
      g={'vigia': [[-1.4, -67.6, -.1], [-3.6, -66.8, -.1]]},
      cam=dict(p=[6.5, 1.7, -71, 4.5, 1.7, -72], l=[0, 1.2, -60, -2, 1.2, -60], c='pico'))
plano(118, env='reno', luz='noite', fx=['travessia'], cena='CEN-41 · C05 · M11 · FX15',
      g={'teo': [[70, -9, .1], [70, -13.6, .1], [70, -18.2, .1], [70, -22.8, .1], [84, -11, .1], [84, -15.6, .1], [84, -20.2, .1]]},
      gm={'teo': [0, -.9]},
      cam=dict(p=[52, 5, 6, 58, 5, 3], l=[66, 0, -16, 74, 0, -22], c='pico'))
# ---------------- Bloco 7: o resultado e o segredo (arquivo) ----------------
plano(128, env='arquivo', luz='interior', fx=['vidas'], cena='arquivo · C01 · FX15 (V11)',
      cam=dict(p=[.2, 2.2, 3.2, .7, 2.35, 2.3], l=[1.4, 2.2, -2.2], c='pico'))
plano(136, env='arquivo', luz='interior', fx=['secreto'], cena='arquivo · C07 · FX03 · V08 → V09',
      cam=dict(p=[.1, 2.5, 1.1, .1, 2.15, .75], l=[.1, 1.05, .1], c='pico'))
# ---------------- Bloco 8: o final fecha o círculo ----------------
plano(141, env='normandia', luz='dia', cena='CEN-37 · C04 · E02',
      acoes=[dict(p='teo', vis=True, x=6.6, z=-3.8, exp='deboche', pose='cintura')],
      cam=dict(p=[1.0, 3.0, 4.0, 1.2, 2.4, 2.4], l=[6.0, 1.2, -4.8], c='pico'))
plano(143, env='normandia', luz='dia', fx=['ergue'], cena='CEN-37 · C15 · E11 · FX03 (V04)',
      acoes=[dict(p='teo', vis=True, x=7.2, z=-4.6, exp='descolado', pose='erguendo')],
      cam=dict(CAM_TQ))
plano(149, env='normandia', luz='dia', cena='CEN-37 · C07 · E02 → piscada · M03',
      acoes=[dict(p='teo', vis=True, x=2.0, z=-4.6, exp='deboche', pose='segurando', prop='pincel'),
             dict(p='teo', kw=152, exp='piscada')],
      cam=dict(p=[2.0, 1.75, -2.5, 2.0, 1.72, -2.85], l=[2.0, 1.65, -4.6], c='pico'))

# ---------------- tempos e legendas ----------------
ini = [0.0 if p['w0'] == 0 else round(W[p['w0']]['s'] - .04, 3) for p in P]
fins = ini[1:] + [FIM]
ROT = []
for k, p in enumerate(P):
    t0, t1 = ini[k], fins[k]
    w1 = P[k + 1]['w0'] if k + 1 < len(P) else len(W)
    # legenda: blocos de 1 a 3 palavras (≤13 letras), na hora da fala (08-edicao C)
    cap, blk, bs = [], [], None
    for i in range(p['w0'], w1):
        txt = palavra(i)
        if not txt: continue
        if blk and (len(blk) == 3 or len(' '.join(blk + [txt])) > 13 or blk[-1][-1] in ',.:?'):
            cap.append([round(max(0, bs - t0), 3), ' '.join(blk)]); blk = []
        if not blk: bs = W[i]['s']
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
        if 'kw' in a: a['t'] = round(max(.01, W[a.pop('kw')]['s'] - t0 - .02), 3)
    ROT.append(s)
(AQUI / 'roteiro.json').write_text(json.dumps(ROT, ensure_ascii=False, indent=0))
print(len(ROT), 'planos; menor', min(r['dur'] for r in ROT), 'maior', max(r['dur'] for r in ROT))
for i, r in enumerate(ROT):
    print(f"{i:2d} {r['t0']:6.2f} {r['dur']:.2f} {r['env']:11s} {' | '.join(c[1] for c in r['cap'])}")
