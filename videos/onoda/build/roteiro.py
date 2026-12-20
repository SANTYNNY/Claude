#!/usr/bin/env python3
"""Roteiro de 'O Soldado que Não Sabia' (roteiros/07-soldado-que-nao-sabia.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 62.4
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {20: 'Hiroo', 31: 'ordem:', 98: 'avisou:', 113: 'comandante.', 119: 'livros.', 127: 'ordem:', 128: 'a'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

O = dict(p='onoda', vis=True)
B = dict(p='onodaB', vis=True)
Z = dict(p='suzuki', vis=True)
TG = dict(p='taniguchi', vis=True)
# ---------------- Bloco 1: gancho (selva, CEN-58) ----------------
plano(0, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C04 · E05 · M09',
      acoes=[dict(B, x=0, z=-2.6, exp='preocupado', pose='segurando', prop='rifle', look=-1)],
      cam=dict(p=[-1.5, 4.5, 4.5, -.6, 2.0, 1.6], l=[0, 1.2, -6, 0, 1.6, -2.6], c='pico'))
plano(6, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E18 · olhar V07',
      acoes=[dict(B, x=0, z=-2.6, exp='desconfiado', pose='segurando', prop='rifle', look=1)],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.65, -2.6], c='pico'))
plano(10, env='selva', luz='dia', fx=['p29'], tremor=[.4, .3], cena='CEN-58 · C01 · E15 · FX15 (V08 → V09)',
      acoes=[dict(B, x=-.5, z=-3.0, exp='determinado', pose='segurando', prop='rifle')],
      cam=dict(p=[.2, 2.0, 2.6, .1, 2.1, 1.6], l=[0, 2.2, -3.2], c='pico'))
# ---------------- Bloco 2: a ordem (1944) ----------------
plano(15, env='selva', luz='alvorada', fx=['p44'], cena='CEN-58 alvorada · C01 · E15 · M03',
      acoes=[dict(O, x=0, z=-2.6, exp='determinado', pose='parado')],
      cam=dict(p=[0, 1.9, 2.8, 0, 1.9, 1.8], l=[0, 2.0, -3.2], c='pico'))
plano(17, env='selva', luz='alvorada', fx=['limpa'], cena='CEN-58 · C07 · E15 · M03 (continência)',
      acoes=[dict(O, x=0, z=-2.6, exp='determinado', pose='acenando')],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.7, -2.6], c='pico'))
plano(22, env='ceuIlha', luz='dia', fx=['voo'], trans='chicote', cena='CHI · CEN-59 · C04 · V12 (avião em cruzeiro)',
      cam=dict(p=[-6, 14, 12, -2, 9, 6], l=[-4, 0, -40, 2, 2, -20], c='pico'))
plano(29, env='selva', luz='alvorada', fx=['limpa'], cena='CEN-58 · C01 · E05 · M09',
      acoes=[dict(O, x=0, z=-2.6, exp='preocupado', pose='segurando', prop='papel')],
      cam=dict(p=[.4, 1.8, 1.4, .3, 1.75, .8], l=[.1, 1.6, -2.6], c='pico'))
plano(32, env='selva', luz='alvorada', fx=['ordem'], cena='CEN-58 · C07 · E15 · M03 · FX (V08)',
      acoes=[dict(O, x=-1.0, z=-2.6, exp='determinado', pose='punho')],
      cam=dict(p=[-.2, 2.1, 2.8, -.1, 2.15, 2.2], l=[-.1, 2.2, -3.2], c='pico'))
# ---------------- Bloco 3: a guerra acaba ----------------
plano(35, env='ceuIlha', luz='dia', fx=['voo45'], cena='CEN-59 · C05 · FX15 (V11)',
      cam=dict(p=[-3, 6.4, 5, 3, 6.4, 5], l=[-1.5, 7.0, -14, 1.5, 7.0, -14], c='pico'))
plano(41, env='ceuIlha', luz='dia', fx=['vooPanf'], cena='CEN-59 · C04 · FX panfletos (V06)',
      cam=dict(p=[0, 7, 5, 0, 5.5, 2.5], l=[0, 3.5, -14, 0, 1.0, -14], c='pico'))
plano(45, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E18 → E06 · M09',
      acoes=[dict(O, x=0, z=-2.6, exp='desconfiado', pose='segurando', prop='panfleto'), dict(p='onoda', kw=51, exp='bravo', pose='punho')],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.65, -2.6], c='pico'))
plano(54, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C02 · M02 (some na mata, V05)',
      acoes=[dict(O, x=0, z=-2.6, exp='determinado', pose='parado', walk=True, vz=-1.6, look=-1)],
      cam=dict(p=[0, 1.8, 1.2, 0, 2.4, 3.6], l=[0, 1.4, -4], c='pico'))
# ---------------- Bloco 4: os anos (selva) ----------------
plano(59, env='selva', luz='dia', fx=['anos'], cena='CEN-58 · C01 · E09 · FX15 contador',
      acoes=[dict(B, x=-.8, z=-2.8, exp='tedio', pose='segurando', prop='rifle')],
      cam=dict(p=[0, 1.9, 2.6, 0, 1.9, 1.8], l=[-.2, 2.0, -3.2], c='pico'))
plano(62, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C05 · E05 · companheiros somem',
      acoes=[dict(B, x=-1.5, z=-2.6, exp='preocupado', pose='parado', look=1),
             dict(p='comp1', vis=True, x=-.3, z=-3.0), dict(p='comp2', vis=True, x=.8, z=-2.8), dict(p='comp3', vis=True, x=1.8, z=-3.2),
             dict(p='comp1', kw=65, vis=False), dict(p='comp2', kw=66, vis=False), dict(p='comp3', kw=68, vis=False)],
      cam=dict(p=[-1.2, 1.8, 2.4, 1.2, 1.8, 2.4], l=[-.6, 1.5, -3, .6, 1.5, -3], c='pico'))
plano(69, env='selva', luz='noite', fx=['janelas'], trans='fusao', cena='FUS · CEN-58 noite · C01 lento · E05 · M11',
      g={'morador': [[-6.2, -18.6], [-2.4, -21.4], [2.8, -19.6], [5.6, -22.2], [-4.4, -19.4]]},
      cam=dict(p=[0, 2.4, 2, 0, 2.3, .4], l=[0, 1.6, -20], c='pico'))
plano(74, env='selva', luz='noite', cena='CEN-58 noite · C07 · E05 · M11 (sem violência na tela)',
      g={'morador': [[-2.0, -20.6], [-3.0, -20.8], [-4.0, -20.4]]},
      cam=dict(p=[-2.2, 1.9, -15.6, -2.6, 1.9, -16.4], l=[-3.0, 1.5, -21], c='pico'))
# ---------------- Bloco 5: a virada (1974) ----------------
plano(82, env='selva', luz='dia', fx=['p74'], cena='CEN-58 · C05 · E03 · M02',
      acoes=[dict(Z, x=-1.4, z=-2.6, exp='feliz', pose='parado', walk=True, vx=.5)],
      cam=dict(p=[-1.8, 1.8, 2.2, .4, 1.8, 2.2], l=[-1.4, 1.6, -3, .2, 1.6, -3], c='pico'))
plano(86, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E16 · M09 · olhar V07',
      acoes=[dict(Z, x=0, z=-2.6, exp='espanto', pose='segurando', prop='camera', look=-1), dict(p='suzuki', kw=91, look=1, exp='desconfiado')],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.65, -2.6], c='pico'))
plano(94, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E04 · aparece V11',
      acoes=[dict(Z, x=-.8, z=-2.4, exp='choque', pose='encolhido', look=1), dict(B, t=.5, x=.8, z=-2.8, exp='desconfiado', pose='segurando', prop='rifle', look=-1)],
      cam=dict(p=[0, 1.8, 1.4, 0, 1.8, 1.0], l=[0, 1.6, -2.6], c='pico'))
plano(96, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E06 · M03',
      acoes=[dict(B, x=0, z=-2.6, exp='bravo', pose='cruzados')],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.65, -2.6], c='pico'))
plano(99, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C11 · E15 · M03',
      acoes=[dict(B, x=0, z=-2.6, exp='determinado', pose='apontando'), dict(Z, x=-1.6, z=-1.6, exp='preocupado', pose='parado', look=1)],
      cam=dict(p=[.8, .9, .6, .9, .8, .2], l=[0, 2.0, -2.6], c='pico'))
# ---------------- Bloco 6: o comandante (livraria, CEN-60) ----------------
plano(107, env='livraria', luz='interior', trans='chicote', cena='CHI · CEN-60 · C04 · E01 · M09',
      acoes=[dict(TG, x=0, z=-1.4, exp='neutro', pose='segurando', prop='livro')],
      cam=dict(p=[-2, 3.2, 3.6, -.6, 2.0, 2.2], l=[0, 1.6, -2, 0, 1.4, -1.2], c='pico'))
plano(114, env='livraria', luz='interior', cena='CEN-60 · C07 · E03 · M03',
      acoes=[dict(TG, x=0, z=-1.4, exp='feliz', pose='cintura')],
      cam=dict(p=[.3, 1.75, .95, .2, 1.72, .6], l=[0, 1.65, -1.4], c='pico'))
plano(120, env='ceuIlha', luz='dia', fx=['voo2'], cena='CEN-59 · C05 · V12 (avião em cruzeiro)',
      cam=dict(p=[-6, 5, 2, 6, 5, 2], l=[-4, 4, -14, 4, 4, -14], c='pico'))
plano(124, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C01 · E15 · E05 · M09',
      acoes=[dict(TG, x=-.6, z=-2.4, exp='determinado', pose='segurando', prop='papel', look=1), dict(B, x=.6, z=-2.8, exp='preocupado', pose='parado', look=-1)],
      cam=dict(p=[0, 1.8, 3.4, 0, 1.8, 2.8], l=[0, 1.5, -2.6], c='pico'))
plano(128, env='selva', luz='dia', fx=['limpa'], cena='CEN-58 · C07 · E13 · M10 (entrega o rifle)',
      acoes=[dict(B, x=0, z=-2.6, exp='alivio', pose='segurando', prop='rifle'), dict(p='onodaB', kw=130, pose='parado', exp='alivio')],
      cam=dict(p=[.3, 1.76, -.1, .2, 1.73, -.45], l=[0, 1.65, -2.6], c='pico'))
# ---------------- Bloco 7: o fecho (Brasil, CEN-61) ----------------
plano(131, env='fazenda', luz='alvorada', trans='fusao', cena='FUS · CEN-61 · C04 · E03 · M11',
      acoes=[dict(p='onodaV', vis=True, x=.4, z=-2.4, exp='feliz', pose='parado')],
      cam=dict(p=[-4, 6, 8, -1.6, 2.6, 4.2], l=[0, 1, -10, .3, 1.4, -2.4], c='pico'))
plano(138, env='fazenda', luz='alvorada', cena='CEN-61 · C07 · E03 → piscada · M03',
      acoes=[dict(p='onodaV', vis=True, x=.4, z=-2.4, exp='feliz', pose='cintura'), dict(p='onodaV', kw=141, exp='piscada')],
      cam=dict(p=[.6, 1.78, .3, .5, 1.74, -.05], l=[.3, 1.6, -2.4], c='pico'))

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
