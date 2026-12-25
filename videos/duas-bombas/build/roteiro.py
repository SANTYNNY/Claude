#!/usr/bin/env python3
"""Roteiro de 'Ele sobreviveu a duas bombas' (roteiros/40-duas-bombas.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 48.77
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {14: '1945.', 16: 'Tsutomu', 68: 'pra', 105: 'Tsutomu', 109: '93', 120: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def tsu(i='tsu', **k): return H(i, **dict(dict(x=0, z=-1.2, exp='neutro'), **k))
plano(0, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 jardim em paz · C02 push-in (V04) · Tsutomu velho olha o céu, vento leve, pétalas · E13',
      acoes=[tsu('tsuV', x=-.3, exp='alivio', look=1)], cam=dict(p=[.9, 1.4, 2.8, .6, 1.5, 1.6], l=[-.3, 1.5, -1.2], fov=50))
plano(7, env='ruaJ', luz='dia', fx=['clarao'], fl=.25, cena='CEN-133 · C07 · corte seco: o clarão branco (FX clarão, V08)', tremor=[.25, .8],
      cam=dict(p=[0, 1.5, 6, 0, 1.6, 5.5], l=[0, 3, -10], fov=54))
plano(13, env='ruaJ', luz='dia', fx=['bonde'], cena='CEN-133 rua japonesa dos anos 40 · C05 travelling (V17) · Japão, 1945, verão', trans='flash',
      cam=dict(p=[-2, 2.0, 7, 1.5, 2.0, 7], l=[-1, 2.0, -10, 1, 2.0, -10], fov=54))
plano(15, env='ruaJ', luz='dia', fx=['limpa'], cena='CEN-133 · C05 travelling · Tsutomu, engenheiro, com a maleta, chega a trabalho (M02, V06) · E01',
      acoes=[tsu(x=-1.6, z=1.0, prop='mala', pose='mala', walk=True, vx=.8, look=1)], cam=dict(p=[-1.6, 1.4, 4.2, .3, 1.4, 4.2], l=[-1.4, 1.2, 1.0, .5, 1.2, 1.0], fov=50))
plano(20, env='tremD', luz='dia', fx=['limpa'], cena='CEN-134 · C07 · ele vai de trem a trabalho para Hiroshima, maleta no colo · E01',
      acoes=[H('tsu', x=-.95, z=-.95, exp='neutro', prop='mala', pose='mala', look=-1), H('pas', x=.95, z=-3.0, exp='tedio', look=-1)], cam=dict(p=[.6, 1.5, .9, .5, 1.48, .6], l=[-.95, 1.3, -.95], fov=50))
plano(28, env='ruaJ', luz='dia', fx=['limpa'], cena='CEN-133 · C16 lente aberta baixa · último dia da viagem: ele anda para a fábrica (M02)',
      acoes=[tsu(x=.6, z=0, prop='mala', pose='mala', walk=True, vz=-.9, look=1, exp='feliz')], cam=dict(p=[.9, .5, 2.4, .9, .5, 1.6], l=[.5, 1.4, -2, .5, 1.4, -3], fov=62))
plano(35, env='ruaJ', luz='dia', fx=['limpa'], cena='CEN-133 · C20 drone (V05) · a rua de manhã vista do alto, ele pequenininho a caminho',
      acoes=[tsu(x=.6, z=0, prop='mala', pose='mala', walk=True, vz=-.9, look=1, exp='feliz')], cam=dict(p=[2, 6, 4, 2.5, 8, 5], l=[.4, 0, -2, .3, 0, -4], fov=52))
plano(40, env='ruaJ', luz='dia', fx=['claraoRua'], fl=rel(43, 40), cena='CEN-133 · C07 · ele olha pra cima: a tela estoura em branco · E04 · FX clarão', tremor=[rel(43, 40), 1.0],
      acoes=[tsu(x=.2, z=-.4, prop='mala', pose='mala', look=1), dict(p='tsu', exp='choque', kw=41)], cam=dict(p=[.8, 1.1, 1.6, .7, 1.0, 1.4], l=[0, 1.9, -1], fov=50))
plano(46, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C03 recuo (V03) · respeito: o jardim, as pombas e o sino lembram a primeira bomba',
      cam=dict(p=[1.0, 2.2, -2.5, 3, 4, 2], l=[1.6, 2.2, -5], fov=50))
plano(53, env='ruaJ', luz='dia', fx=['poeira'], cena='CEN-133 coberta de poeira · C21 holandesa (V04) · em silêncio, ele se levanta com a faixa · E05 · FX poeira',
      acoes=[tsu('tsuF', x=0, z=-.6, exp='preocupado', pose='encolhido'), dict(p='tsuF', pose='parado', kw=58), dict(p='tsuF', exp='alivio', kw=59)], cam=dict(p=[.9, 1.3, 1.8, .8, 1.25, 1.5], l=[0, 1.3, -.6], fov=50, roll=[0, -12]))
plano(56, env='ruaJ', luz='dia', fx=['poeira'], cena='CEN-133 com poeira · C25 close (V07) · quase surdo, mas vivo · E05',
      acoes=[tsu('tsuF', x=0, z=-.6, exp='preocupado'), dict(p='tsuF', exp='alivio', kw=59)], cam=dict(p=[-.35, 1.65, .4, -.32, 1.62, .2], l=[0, 1.5, -.6], fov=44))
plano(60, env='tremD', luz='dia', fx=['limpa'], cena='CEN-134 trem de época por dentro · C24 por cima do ombro (V07) · pega o trem de volta, cansado · E09',
      acoes=[H('tsuF', x=-.95, z=-.95, exp='tedio', look=-1), H('pas', x=.95, z=-3.0, exp='tedio', look=-1)], cam=dict(p=[.5, 1.6, 1.1, .4, 1.58, .8], l=[-1.6, 1.4, -1.6], fov=52))
plano(70, env='tremD', luz='dia', fx=['limpa'], cena='CEN-134 · C05 · a paisagem passa: voltando para Nagasaki',
      acoes=[H('tsuF', x=-.95, z=-.95, exp='sono', look=-1)], cam=dict(p=[.9, 1.5, .6, .9, 1.5, -.4], l=[-.9, 1.4, -1.0, -.9, 1.4, -2.0], fov=50))
plano(72, env='escrit', luz='dia', fx=['limpa'], cena='CEN-135 escritório da fábrica · C11 · dois dias depois, todo enfaixado · E05',
      acoes=[H('tsuF', x=-.8, z=-1.4, exp='preocupado', pose='apontando', look=1), H('chefe', x=.9, z=-1.6, exp='desconfiado', pose='cruzados', look=-1)], cam=dict(p=[0, 1.5, 2.2, 0, 1.45, 1.8], l=[0, 1.2, -1.5], fov=52))
plano(75, env='escrit', luz='dia', fx=['limpa'], cena='CEN-135 · C25 close · todo enfaixado · E05',
      acoes=[H('tsuF', x=-.8, z=-1.4, exp='preocupado', look=1)], cam=dict(p=[-1.2, 1.65, -.4, -1.15, 1.62, -.6], l=[-.8, 1.5, -1.4], fov=44))
plano(77, env='escrit', luz='dia', fx=['limpa'], cena='CEN-135 · C25 close · ele conta pro chefe o que viu · E04',
      acoes=[H('tsuF', x=-.8, z=-1.4, exp='espanto', pose='erguendo', look=1), H('chefe', x=.9, z=-1.6, vis=False)], cam=dict(p=[-.2, 1.6, -.2, -.25, 1.58, -.45], l=[-.8, 1.45, -1.4], fov=44))
plano(81, env='escrit', luz='dia', fx=['limpa'], cena='CEN-135 · C25 close · o chefe não acredita · E18',
      acoes=[H('chefe', x=.9, z=-1.6, exp='desconfiado', pose='cruzados', look=-1)], cam=dict(p=[.3, 1.6, -.4, .35, 1.58, -.6], l=[.9, 1.45, -1.6], fov=44))
plano(86, env='escrit', luz='dia', fx=['janela'], fl=rel(90, 86), cena='CEN-135 · C02 push-in · a janela estoura em branco de novo (V08) · FX clarão', tremor=[rel(90, 86), 1.0],
      acoes=[H('tsuF', x=-.8, z=-1.4, exp='choque', look=1), H('chefe', x=.9, z=-1.6, exp='choque', look=-1)], cam=dict(p=[0, 1.6, 1.6, 0, 1.6, .9], l=[0, 1.8, -4.8], fov=52))
plano(93, env='ruaJ', luz='dia', fx=['poeira'], cena='CEN-133 coberta de poeira · C04 descendo (V05) · a segunda bomba, na cidade dele · respeito, sem mostrar vítimas',
      cam=dict(p=[0, 7, 6, 0, 3, 5], l=[0, 1, -6], fov=54))
plano(96, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C02 push-in · na cidade dele: o sino em silêncio, respeito',
      cam=dict(p=[-.5, 1.8, -1.5, .2, 2.0, -3.0], l=[1.6, 2.2, -5], fov=50))
plano(99, env='ruaJ', luz='dia', fx=['poeira'], cena='CEN-133 · C07 · ele se levanta protegendo os olhos e sobrevive outra vez · E15',
      acoes=[tsu('tsuF', x=0, z=-.6, exp='esforco', pose='erguendo'), dict(p='tsuF', exp='determinado', pose='parado', kw=102)], cam=dict(p=[-.8, 1.0, 1.8, -.7, 1.0, 1.5], l=[0, 1.4, -.6], fov=50))
plano(104, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C07 · envelhece em cortes: aos 40 (V10)',
      acoes=[tsu('tsu', x=-.3, exp='feliz', look=1)], cam=dict(p=[.6, 1.5, 1.4, .55, 1.48, 1.2], l=[-.3, 1.4, -1.2], fov=48))
plano(107, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C07 · aos 60 (V10)',
      acoes=[tsu('tsu60', x=-.3, exp='feliz', look=1)], cam=dict(p=[-.4, 1.5, 1.4, -.35, 1.48, 1.2], l=[-.3, 1.4, -1.2], fov=48))
plano(109, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C07 · aos 93 anos (V10) · E03',
      acoes=[tsu('tsuV', x=-.3, exp='feliz', look=1)], cam=dict(p=[.2, 1.5, 1.2, .15, 1.48, 1.0], l=[-.3, 1.4, -1.2], fov=48))
plano(111, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C05 travelling · passou a vida contando a história (M06 gesto)',
      acoes=[H('tsuV', x=-1.4, z=-2, exp='feliz', pose='apontando', look=1)], cam=dict(p=[1.4, 1.4, 2.0, -.2, 1.4, 2.0], l=[-.5, 1.2, -2, -1.4, 1.2, -2], fov=50))
plano(116, env='jardim', luz='dia', fx=['limpa'], cena='CEN-136 · C25 close · contando a história dele · E03',
      acoes=[H('tsuV', x=-1.4, z=-2, exp='feliz', pose='apontando', look=1)], cam=dict(p=[-1.0, 1.7, -.8, -1.05, 1.68, -1.0], l=[-1.4, 1.55, -2], fov=44))
plano(120, env='jardim', luz='dia', fx=['voa'], voa=1, cena='CEN-136 · C20 drone subindo (V03) · pra que nunca mais acontecesse: as pombas voam',
      acoes=[H('tsuV', x=-.3, z=-1.2, exp='alivio', look=1)], cam=dict(p=[.3, 1.6, 1.0, 1, 9, 6], l=[-.3, 1.5, -1.2, 0, 3, -8], fov=52))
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
