#!/usr/bin/env python3
"""Roteiro dos 'Táxis do Marne' (roteiros/01-exercito-fantasma.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
W = json.loads((AQUI / 'palavras.json').read_text())
FIM = 61.9
# grafia do roteiro (o reconhecimento errou nomes próprios)
TXT = {8: 'guerra…', 10: 'táxi.', 12: '7', 14: 'setembro,', 33: 'Gallieni', 51: 'táxis.', 57: 'o', 58: 'táxi', 62: 'Uns',
       101: 'Marne.', 125: 'batalha,', 133: 'Setenta', 136: 'doze', 142: 'táxi', 37: 'rápido.', 36: 'reforços.',
       29: 'Bordeaux.', 55: 'Paris:', 77: 'adentro,', 78: ''}

def palavra(i):
    return TXT.get(i, W[i]['w'].strip())

# táxi por dentro: posições
LULU_FR = dict(p='lulu', vis=True, x=.42, y=.12, z=-.1)      # visto pelo para-brisa (câmera na frente)
LULU_TR = dict(p='lulu', vis=True, x=.35, y=.2, z=.62)       # visto do banco de trás, virado para trás
CAM_FR = lambda a=0: dict(p=[.42 + a, 1.88, -1.85, .42 + a, 1.85, -1.6], l=[.42, 1.55, .6], c='pico_suave', fov=60)
BANCO = [[-.62, 2.0, .22, .78], [-.2, 2.05, .2, .8], [.2, 2.0, .22, .78], [.62, 2.05, .2, .8]]

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

# ---------------- Bloco 1: gancho absurdo ----------------
plano(0, env='rua', luz='noite', cena='CEN-34 · C01 · E09 · M01 · FX15',
      acoes=[dict(p='lulu', vis=True, x=2.25, y=.35, z=-.55, s=.82, exp='tedio', pose='dirigindo')],
      cam=dict(p=[6.2, 1.9, -5.2, 5.2, 1.8, -4.2], l=[2.1, 1.65, -.6], c='pico'))
plano(2, env='invalides', luz='noite', cena='CEN-35 · C04 · M11',
      g={'soldado': [[-6.4, 1.6], [-5.6, 2.2], [-4.8, 1.7], [-1.4, 1.7], [-.6, 2.3], [.2, 1.6], [3.6, 1.7], [4.4, 2.2], [5.2, 1.6], [8.6, 1.8], [9.4, 2.2], [-9.6, 1.9]]},
      gm={'soldado': [0, -.5]},
      cam=dict(p=[1.5, 1.6, 9, 1.5, 9, 15], l=[0, 1.4, 0, 0, 0, -12], c='pico'))
plano(6, env='invalides', luz='noite', cena='CEN-35 · C01 · E05 · FX01',
      acoes=[dict(p='soldado', vis=True, x=3.45, z=.45, exp='preocupado', pose='encolhido')],
      g={'soldado': [[3.1, .85], [3.75, .9], [3.4, 1.25]]},
      cam=dict(p=[6, 1.75, 3.8, 5.4, 1.7, 3.1], l=[3.3, 1.45, .4], c='pico_suave'))
plano(9, env='taxi', luz='interior', fundo='inv', mov=False, tax=[.75, False, False], fx=['taxOn'], cena='CEN-20 · C07 · E02 · M03',
      acoes=[dict(LULU_TR, exp='deboche', pose='botao', look=-1)],
      cam=dict(p=[.45, 2.0, 2.2, .35, 1.98, 1.95], l=[-.15, 1.55, -.3], c='pico_suave', fov=60))
# ---------------- Bloco 2: as informações ----------------
plano(11, env='rua', luz='noite', cena='CEN-34 · C04 · FX15',
      cam=dict(p=[2, 19, 30, 3, 21, 12], l=[3, 15, -60, 4, 20, -150], c='pico'))
plano(12, env='gabinete', luz='interior', fx=['calendario'], cena='CEN-13 · C07',
      cam=dict(p=[2.25, 2.62, -1.9, 2.3, 2.62, -2.5], l=[2.4, 2.58, -3.97], c='pico_suave'))
plano(15, env='invalides', luz='noite', cena='CEN-35 · C10 · FX15',
      cam=dict(p=[0, 1.6, 14, 0, 1.7, 13], l=[0, 2.5, 0, 0, 30, -60], c='pico'))
plano(17, env='campo', luz='noite', cena='CEN-09 · C05 · M02 · M11 · E15',
      acoes=[dict(p='alemao', vis=False, walk=True, exp='determinado', pose='parado')],
      g={'alemao': [[-7.5, -6], [-6, -6.4], [-4.5, -6], [-3, -6.4], [-7.5, -8.2], [-6, -8.6], [-4.5, -8.2], [-3, -8.6]]},
      gm={'alemao': [1.3, 0]},
      cam=dict(p=[-7, 1.3, 1.5, -4.5, 1.3, 1.5], l=[-6.5, 1.3, -7, -4, 1.3, -7], c='geo'))
plano(20, env='gabinete', luz='interior', mapa=[0, 0], fx=['seta'], cena='CEN-13 · C07',
      cam=dict(p=[.6, 3.0, 1.5, .5, 2.65, 1.05], l=[.55, 1.1, -.2], c='pico_suave'))
plano(25, env='rua', luz='noite', trans='chicote', fx=['minFoge'], obj={'carroMinRua': True}, cena='CHI · CEN-34 · C11 · E05 · FX01 · M02',
      acoes=[dict(p='ministro', vis=True, x=.4, z=6.4, vx=-1.3, vz=-1.7, walk=True, exp='preocupado', pose='mala', prop='mala')],
      g={'ministro': [[1.4, 7.4], [-.4, 8.2]]}, gm={'ministro': [-1.3, -1.7]},
      cam=dict(p=[3.5, 1.6, 11, 3, 1.5, 10], l=[-.4, 1.2, 4], c='freio'))
plano(28, env='estrada', luz='noite', lead=-300, fx=['carroEstrada'], cena='CEN-36 · C05 · FX04',
      cam=dict(p=[33.5, 1.5, 12.5, 32, 1.5, 12.5], l=[29, 1.7, 7, 31, 1.6, 6], c='geo'))
# ---------------- Bloco 3: o problema crescendo ----------------
plano(30, env='gabinete', luz='interior', mapa=[1, 0], cena='CEN-13 · C01 · E15',
      acoes=[dict(p='gallieni', vis=True, x=-1.3, z=-2.4, exp='neutro', pose='cruzados', look=-1),
             dict(p='gallieni', kw=33, exp='determinado', look=0)],
      cam=dict(p=[-.3, 1.65, 2.6, -.6, 1.65, 1.6], l=[-1.2, 1.5, -2.4], c='pico'))
plano(34, env='gabinete', luz='interior', mapa=[1, 0], cena='CEN-13 · C07 · M03',
      acoes=[dict(p='gallieni', vis=True, x=-.55, z=-1.45, exp='determinado', pose='apontando')],
      cam=dict(p=[.9, 2.5, 2.1, .7, 2.3, 1.6], l=[-.1, 1.5, -.6], c='pico_suave'))
plano(37, env='gabinete', luz='interior', mapa=[1, 0], tremor=[0, .35], cena='CEN-13 · C15 · E07 · M03',
      acoes=[dict(p='gallieni', vis=True, x=0, z=-1.7, exp='grito', pose='punho')],
      cam=dict(p=[0, 1.12, .7, 0, 1.18, .35], l=[0, 1.75, -1.7], c='freio'))
plano(38, env='gabinete', luz='interior', fx=['trem'], obj={'trem': True}, cena='CEN-13 · C05 · FX04',
      cam=dict(p=[.75, 1.45, 1.05, .5, 1.4, .9], l=[-.35, 1.2, .2], c='geo'))
plano(41, env='rua', luz='noite', tremor=[.1, .4], cena='CEN-34 · C01 · E05 → E16 em coro · M11',
      acoes=[dict(p='soldado', vis=True, x=0, z=2.2, exp='preocupado', pose='encolhido'), dict(p='soldado', kw=43, exp='espanto')],
      g={'soldado': [[-.75, 2.0], [.75, 2.05], [-.4, 1.4], [.4, 1.35], [-1.3, 1.6], [1.3, 1.6], [0, .8], [-.9, .6], [.9, .7]]},
      cam=dict(p=[0, 1.7, 5.2, 0, 1.65, 4.4], l=[0, 1.45, 1.5], c='pico_suave'))
plano(44, env='gabinete', luz='interior', cena='CEN-13 · C02 · E09',
      acoes=[dict(p='gallieni', vis=True, x=-2.2, z=-2.7, exp='tedio', pose='cruzados', look=-1)],
      cam=dict(p=[-1.7, 1.85, -.4, -1.2, 1.95, 1.6], l=[-2.5, 1.95, -3.6], c='pico'))
plano(48, env='rua', luz='noite', cena='CEN-34 · C06 · E02',
      cam=dict(p=[-1, 7, 9, -.6, 6, 5], l=[0, 0, -14], c='pico_suave'))
plano(52, env='gabinete', luz='interior', fx=['req'], obj={'papel': True}, cena='CEN-13 · C07 · C14',
      cam=dict(p=[1.25, 1.95, 1.55, 1.05, 1.8, 1.25], l=[.6, 1.12, .5], c='pico_suave'))
plano(56, env='rua', luz='noite', fx=['freiam'], cena='CEN-34 · C05 · FX04 · M11 · E04',
      acoes=[dict(p='lulu', vis=True, x=2.25, y=.35, z=-.55, s=.82, exp='neutro', pose='dirigindo'),
             dict(p='lulu', kw=61, exp='choque', pose='segurando', prop='papel')],
      cam=dict(p=[-2.6, 1.5, 5.5, -1.6, 1.5, 4.2], l=[1.2, 1.3, -6], c='freio'))
plano(62, env='invalides', luz='noite', fx=['placa600'], cena='CEN-35 · C04 · FX15',
      cam=dict(p=[0, 11, 17, 0, 9, 13.5], l=[0, 1, -10, 0, 2.5, -8], c='pico'))
plano(65, env='invalides', luz='noite', cena='CEN-35 · C05 · FX15',
      cam=dict(p=[-11, 1.5, 3.6, 7, 1.5, 3.6], l=[-11, 1.1, -5, 7, 1.1, -5], c='deriva'))
plano(69, env='invalides', luz='noite', cena='CEN-35 · C01 · M11 · E05',
      acoes=[dict(p='soldado', vis=True, x=3.6, z=.7, exp='preocupado', pose='parado', walk=True, vx=-.9)],
      g={'soldado': [[4.5, .7], [5.4, .7], [6.3, .7], [7.2, .7]]}, gm={'soldado': [-.9, 0]},
      cam=dict(p=[6.6, 1.65, 5.2, 5.8, 1.6, 4.4], l=[3.6, 1.3, 0], c='pico_suave'))
plano(71, env='taxi', luz='interior', fundo='inv', cena='CEN-20 · C07 · E08 · FX01',
      acoes=[dict(p='soldado', vis=True, x=0, y=.22, z=2.0, s=.82, exp='esforco', pose='encolhido')],
      g={'soldado': BANCO},
      cam=dict(p=[0, 1.95, -.55, 0, 1.9, -.25], l=[0, 1.55, 2.2], c='pico_suave', fov=50))
plano(74, env='taxi', luz='interior', fundo='est', mov=True, tax=[3.4, True, True], cena='CEN-20 · C01 · E15 · M09',
      acoes=[dict(LULU_FR, exp='determinado', pose='dirigindo')],
      cam=CAM_FR())
plano(76, env='estrada', luz='noite', lead=0, cena='CEN-36 · C05 · FX04 · M09',
      cam=dict(p=[-10, 2.5, 3.1, -5, 2.4, 3.1], l=[-1, 1.1, 0, 2, 1.1, 0], c='geo', rel='lead'))
plano(79, env='estrada', luz='noite', lead=52, cena='CEN-36 · C05 · E09',
      cam=dict(p=[64.5, 1.7, 12.5, 63.5, 1.7, 12], l=[59, 1.6, 7], c='geo'))
plano(83, env='estrada', luz='noite', lead=30, cena='CEN-36 · C04 · FX15',
      cam=dict(p=[-8, 6, 14, -14, 22, 24], l=[-18, 0, 0, -30, 0, -2], c='pico', rel='lead'))
plano(87, env='taxi', luz='interior', fundo='est', mov=True, cena='CEN-20 · C01 · E17 → E04',
      acoes=[dict(p='soldado', vis=True, x=.15, y=.22, z=2.0, s=.82, exp='sono', pose='encolhido'),
             dict(p='soldado', t=.55, exp='choque')],
      g={'soldado': [[-.45, 2.05, .2, .8], [.65, 2.0, .22, .78]]},
      cam=dict(p=[.05, 1.85, .2, .1, 1.85, .45], l=[.1, 1.6, 2.2], c='pico_suave', fov=48))
plano(89, env='campo', luz='noite', cena='CEN-09 · C05 · M02 · M11',
      acoes=[dict(p='soldado', vis=False, walk=True, exp='determinado', pose='parado')],
      g={'soldado': [[-8, -3], [-6.8, -3.4], [-5.6, -3], [-4.4, -3.4], [-3.2, -3], [-2, -3.4], [-8.6, -5], [-7.4, -5.4], [-6.2, -5], [-5, -5.4]]},
      gm={'soldado': [2.2, 0]},
      cam=dict(p=[-7.5, 1.4, 4, -4, 1.4, 4], l=[-6.5, 1.2, -4, -3, 1.2, -4], c='geo'))
plano(92, env='taxi', luz='interior', fundo='est', mov=True, trans='chicote', cena='CHI · CEN-20 · C11 · E14 · FX01',
      acoes=[dict(LULU_FR, exp='nervoso', pose='dirigindo', look=1)],
      cam=dict(CAM_FR(-.15), c='freio'))
plano(96, env='campo', luz='alvorada', trans='fusao', cena='FUS · CEN-09 · C04 · M11',
      acoes=[dict(p='soldado', vis=False, walk=True, exp='determinado', pose='parado')],
      g={'soldado': [[-9.1 + i * 1.4, -7 + (i % 2) * .7] for i in range(14)]}, gm={'soldado': [0, -.5]},
      cam=dict(p=[0, 1.6, 1.5, 0, 4.5, 5], l=[0, 1.2, -7, 0, .6, -12], c='pico'))
plano(99, env='campo', luz='alvorada', cena='CEN-09 · C01',
      cam=dict(p=[5.5, 1.7, -17, 4, 1.8, -21.3], l=[3, 1.8, -25.2], c='pico'))
plano(102, env='campo', luz='alvorada', cena='CEN-11 · C15 · E04',
      acoes=[dict(p='alemao', vis=True, x=0, y=.1, z=-44.65, exp='espanto', pose='parado')],
      cam=dict(p=[0, .75, -40.6, 0, .85, -41.8], l=[0, 1.95, -44.65], c='freio'))
plano(105, env='gabinete', luz='interior', mapa=[1, 0], fx=['recua'], cena='CEN-13 · C07 · M02',
      cam=dict(p=[.5, 2.65, 1.05, .6, 3.0, 1.5], l=[.55, 1.1, -.2], c='pico_suave'))
plano(109, env='gabinete', luz='interior', mapa=[1, 1], cena='CEN-13 · C01 · E05 → E13 → E02 · FX01',
      acoes=[dict(p='gallieni', vis=True, x=0, z=-1.7, exp='preocupado', pose='cruzados'), dict(p='gallieni', kw=110, exp='alivio', pose='parado'), dict(p='gallieni', t=1.25, exp='deboche', pose='cintura')],
      cam=dict(p=[0, 1.75, 1.6, 0, 1.75, .8], l=[0, 1.62, -1.7], c='pico'))
# ---------------- Bloco 4: a virada ----------------
plano(111, env='taxi', luz='interior', fundo='est', mov=False, tax=[24.5, True, True], cena='CEN-20 · C07',
      cam=dict(p=[-.2, 1.82, -.05, -.32, 1.74, -.38], l=[-.55, 1.62, -.86], c='pico_suave'))
plano(116, env='taxi', luz='interior', fundo='est', mov=False, tax=[27.1, True, True], cena='CEN-20 · C01 · E18 → E02 · M03',
      acoes=[dict(LULU_TR, exp='desconfiado', pose='apontando', look=-1), dict(p='lulu', kw=119, exp='deboche', look=0)],
      cam=dict(p=[.75, 2.0, 2.2, .6, 1.98, 1.95], l=[-.1, 1.55, -.3], c='pico_suave', fov=60))
plano(120, env='taxi', luz='interior', fundo='est', mov=False, tax=[29.6, True, True], fx=['taxRapido'], tremor=[0, 1.4], cena='CEN-20 · C07 · C14 · FX03',
      cam=dict(p=[-.28, 1.76, -.32, -.36, 1.7, -.5], l=[-.55, 1.62, -.86], c='pico_suave'))
plano(123, env='gabinete', luz='interiorDia', trans='fusao', obj={'trem': False, 'papel': False}, cena='FUS · CEN-13 · C01',
      acoes=[dict(p='ministro', vis=True, x=-1.7, z=-1.4, exp='neutro', pose='parado')],
      cam=dict(p=[.9, 1.9, 2.6, .5, 1.8, 1.9], l=[-1.2, 1.4, -1.1], c='pico'))
plano(126, env='gabinete', luz='interiorDia', fx=['recibos'], obj={'trem': False, 'papel': False}, cena='CEN-13 · C07 · FX04 · C14',
      cam=dict(p=[.5, 1.85, 1.6, .35, 1.75, 1.3], l=[-.5, 1.2, .3], c='pico_suave'))
plano(129, env='gabinete', luz='interiorDia', fx=['pago'], obj={'trem': False, 'papel': False}, cena='CEN-13 · C01 · E01 → E04 · C07 · C14',
      acoes=[dict(p='ministro', vis=True, x=-1.55, z=-.75, exp='neutro', pose='segurando', prop='papel'), dict(p='ministro', kw=132, exp='choque')],
      cam=dict(p=[.9, 1.95, 1.9, .7, 1.85, 1.55], l=[-.75, 1.4, -.1], c='pico_suave'))
plano(133, env='gabinete', luz='interiorDia', fx=['conta'], obj={'trem': False, 'papel': False, 'pago': True, 'pilha': True}, cena='gráfico · C01',
      cam=dict(p=[0, 2.4, 3.3, 0, 2.5, 2.6], l=[0, 2.55, -1.6], c='pico'))
plano(135, env='rua', luz='noite', fx=['dinheiro'], cena='CEN-34 · C04 · FX10 · E16 → E03',
      acoes=[dict(p='lulu', vis=True, x=0, z=2, exp='espanto', pose='parado'), dict(p='lulu', kw=137, exp='feliz', pose='comemora')],
      cam=dict(p=[0, 1.35, 6.2, 0, 2.3, 7.6], l=[0, 1.45, 2, 0, 1.5, 2], c='pico'))
plano(138, env='invalides', luz='dia', cena='CEN-35 · C04',
      cam=dict(p=[0, 2, 13, 0, 8, 17], l=[0, 1.2, 0, 0, 0, -10], c='pico'))
plano(143, env='taxi', luz='interiorDia', fundo='dia', mov=False, tax=[70012, False, True], cena='CEN-20 · C01 · E02',
      acoes=[dict(LULU_FR, exp='deboche', pose='contando')],
      cam=dict(CAM_FR(), c='pico_suave'))
plano(146, env='taxi', luz='interiorDia', fundo='dia', mov=False, tax=[70012, False, True], fx=['bandeiraSobe'], cena='CEN-20 · C01 · E02 → piscada · M03',
      acoes=[dict(LULU_TR, exp='deboche', pose='botao', look=-1), dict(p='lulu', kw=149, exp='piscada', look=0, pose='parado')],
      cam=dict(p=[.75, 2.0, 2.2, .6, 1.98, 1.95], l=[-.1, 1.55, -.3], c='pico_suave', fov=60))

# ---------------- tempos e legendas ----------------
ini = [0.0 if p['w0'] == 0 else round(W[p['w0']]['s'] - .04, 3) for p in P]
fins = ini[1:] + [FIM]
ROT = []
for k, p in enumerate(P):
    t0, t1 = ini[k], fins[k]
    if p.get('trans') == 'chicote':      # o corte do chicote cai 0,1 s depois de começar
        pass
    w1 = P[k + 1]['w0'] if k + 1 < len(P) else len(W)
    # legenda: blocos de 1 a 3 palavras (≤13 letras), na hora da fala (08-edicao C)
    cap, blk, bs = [], [], None
    for i in range(p['w0'], w1):
        txt = palavra(i)
        if not txt: continue
        if blk and (len(blk) == 3 or len(' '.join(blk + [txt])) > 13 or blk[-1][-1] in ',.:'):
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
    print(f"{i:2d} {r['t0']:6.2f} {r['dur']:.2f} {r['env']:9s} {' | '.join(c[1] for c in r['cap'])}")
