#!/usr/bin/env python3
"""Roteiro de 'Ela caiu do céu' (roteiros/39-juliane.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 56.69
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {6: '3', 18: '1971,', 22: '17'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def jul(**k): return H('jul', **dict(dict(x=0, z=-1.0, exp='neutro'), **k))
def cai_cam(d, a): return dict(p=[2.2 * a, .9, 2.6, 1.6 * a, .7, 2.0], l=[0, .8, 0], fov=50, roll=[-12 * a, 14 * a])
plano(0, env='ceuT', luz='dia', fx=['cai'], cena='CEN-120T céu de tempestade · C22 vertigem (V02) · a poltrona girando entre as nuvens, a menina presa nela · E04',
      acoes=[H('jul', x=0, y=.5, z=.3, s=.8, exp='choque', pose='encolhido')], cam=cai_cam(3.2, 1))
plano(11, env='selva', luz='dia', fx=['acorda'], cena='CEN-131 floresta amazônica · C04 descendo (V05) · ela abre os olhos no chão da floresta · E16',
      acoes=[jul(x=-.2, z=-1.2, exp='sono', pose='encolhido'), dict(p='jul', exp='espanto', kw=12)], cam=dict(p=[.4, 4.5, 1.2, .3, 1.5, 1.4], l=[-.2, .6, -1.2], fov=50))
plano(13, env='ceuT', luz='dia', fx=['entardecer'], cena='CEN-120T ao entardecer · C05 travelling (V17) · avião de hélice sobre a selva, véspera de Natal', trans='flash',
      cam=dict(p=[14, 3, -6, 10, 3, 6], l=[0, 0, 0, 0, 0, 8], fov=50))
plano(19, env='ceuT', luz='dia', fx=['janela'], cena='CEN-120T · C25 close · Juliane, 17 anos, na poltrona, feliz, luz do entardecer · E03',
      acoes=[H('jul', x=0, y=.5, z=.3, s=.8, exp='feliz', look=1)], cam=dict(p=[.5, 1.75, 1.7, .45, 1.72, 1.45], l=[0, 1.6, .3], fov=40))
plano(24, env='ceuT', luz='dia', fx=['entardecer'], cena='CEN-120T · C20 drone (V05) · o avião voa sobre a Amazônia',
      cam=dict(p=[-6, 8, 10, -10, 14, 16], l=[0, 0, 2, 0, -10, 6], fov=52))
plano(28, env='ceuT', luz='dia', fx=['sacode'], cena='CEN-120T · C21 holandesa (V04) · o avião sacode entre nuvens escuras · tremor', tremor=[0, 2.4],
      cam=dict(p=[6, 1.5, 6, 5, 1.2, 9], l=[0, 0, 2, 0, 0, 5], fov=48, roll=[0, -14]))
plano(34, env='ceuT', luz='dia', fx=['raio'], hit=rel(36, 34), cena='CEN-120T · C07 · o raio atinge a asa: clarão, corte seco (V08) · FX clarão', tremor=[rel(36, 34), .6],
      cam=dict(p=[-9, 2.5, 6, -8.5, 2.3, 7.5], l=[-3, 0, 2, -3, 0, 4], fov=46))
plano(40, env='ceuT', luz='dia', fx=['parte'], cena='CEN-120T · C03 recuo (V03) · o avião se parte no ar, pedaços voando', trans='flash', tremor=[0, 1.2],
      cam=dict(p=[-6, 3, 7, -10, 5, 11], l=[-1, -1, 0], fov=50))
plano(46, env='ceuT', luz='dia', fx=['cai'], cena='CEN-120T · C23 vista de cima (V02) · ela cai presa na poltrona, girando · E04',
      acoes=[H('jul', x=0, y=.5, z=.3, s=.8, exp='choque', pose='encolhido')], cam=dict(p=[.2, 4.5, 1.8, .1, 3.2, 1.2], l=[0, .6, .2], fov=50, roll=[0, 25]))
plano(52, env='selva', luz='dia', fx=['acorda'], cena='CEN-131 · C16 lente aberta baixa · acordou no chão da floresta, a poltrona ao lado · E16',
      acoes=[jul(x=-.3, z=-1.0, exp='espanto', pose='encolhido')], cam=dict(p=[.9, .45, 1.4, .8, .5, 1.1], l=[-.1, .7, -1.2], fov=62))
plano(58, env='selva', luz='dia', fx=['acorda'], cena='CEN-131 · C03 recuo (V03) · pequenina entre árvores gigantes, machucada e sozinha · E05',
      acoes=[jul(x=-.3, z=-1.0, exp='preocupado')], cam=dict(p=[.3, 1.4, 1.2, 1.5, 6, 9], l=[-.3, 1.0, -1.0, -.3, 3, -3], fov=52))
plano(61, env='selva', luz='dia', fx=['limpa'], cena='CEN-131 · C25 close (V04) · mas ela sabia uma coisa · E15 determinada',
      acoes=[jul(x=0, z=-1.0, exp='determinado', look=-1)], cam=dict(p=[.45, 1.55, .3, .4, 1.52, .05], l=[0, 1.4, -1.0], fov=44))
plano(66, env='selva', luz='dia', fx=['sepia'], cena='CEN-131 em lembrança (sépia) · C17 primeiro plano desfocado (V07) · os pais estudavam a selva: o pai com o binóculo · E03',
      acoes=[H('pai', x=-.4, z=-1.5, exp='feliz', pose='segurando', prop='binoculo', look=1)], cam=dict(p=[1.4, 1.3, 1.6, 1.2, 1.3, 1.3], l=[-.4, 1.2, -1.5], fov=48, foco=[2.5, 2.4]))
plano(73, env='selva', luz='dia', fx=['sepia'], cena='CEN-131 em lembrança · C07 · o pai ensina, a filha escuta · E03',
      acoes=[H('pai', x=-.7, z=-1.6, exp='feliz', pose='apontando', look=1), H('jul', x=.5, z=-1.2, s=.85, exp='feliz', look=-1)], cam=dict(p=[0, 1.3, 2.4, -.1, 1.28, 2.1], l=[-.1, 1.1, -1.4], fov=50))
plano(77, env='selva', luz='dia', fx=['sepia'], cena='CEN-131 em lembrança · C25 close · "se você se perder, procura água" · E15',
      acoes=[H('pai', x=0, z=-1.4, exp='determinado', pose='apontando', look=1)], cam=dict(p=[-.4, 1.65, -.3, -.35, 1.62, -.5], l=[0, 1.5, -1.4], fov=44))
plano(81, env='selva', luz='dia', fx=['riacho'], cena='CEN-131 · C02 push-in (V04) · a água brilhando entre as folhas',
      cam=dict(p=[1.2, 1.0, -6, 1.7, .7, -8], l=[2.6, .1, -11], fov=50))
plano(83, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 rio na selva · C20 drone (V05) · segue o rio',
      cam=dict(p=[0, 10, 8, 0, 16, 2], l=[0, 0, -10, 0, 0, -30], fov=54))
plano(86, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C05 travelling (V17) · o rio leva até as pessoas',
      cam=dict(p=[3, 2.2, 6, 1, 2.2, 1], l=[-1, 1.5, -20, -2, 1.2, -28], fov=50))
plano(92, env='selva', luz='dia', fx=['riacho'], cena='CEN-131 · C24 por cima do ombro (V07) · ela acha o riacho e se levanta · E15',
      acoes=[jul(x=1.2, z=-4.5, exp='determinado', look=1)], cam=dict(p=[.6, 1.6, -2.6, .7, 1.58, -2.9], l=[2.6, .4, -10], fov=52))
plano(98, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C05 travelling · foi andando pela margem (M02, V06)',
      acoes=[H('jul', x=-4.4, z=-2, exp='determinado', walk=True, vz=-1.0, look=1)], cam=dict(p=[-1.6, 1.4, .8, -1.6, 1.4, -1.0], l=[-4.4, 1.0, -2.5, -4.4, 1.0, -4.0], fov=50))
plano(100, env='rioS', luz='dia', fx=['nada'], ox=-1.5, oz=-4, cena='CEN-132 · C07 · nadando no rio marrom (ondinhas) · E10',
      acoes=[H('jul', x=-1.5, y=-.55, z=-4, exp='esforco', look=-1)], cam=dict(p=[0, 1.0, -1.2, -.2, .9, -1.6], l=[-1.5, .5, -4], fov=48))
plano(101, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C25 close · com fome · E05',
      acoes=[H('jul', x=-4.4, z=-4, exp='preocupado', look=1)], cam=dict(p=[-3.9, 1.6, -2.9, -3.95, 1.58, -3.1], l=[-4.4, 1.45, -4], fov=44))
plano(103, env='selva', luz='dia', fx=['limpa'], cena='CEN-131 · C07 · picada de inseto, as borboletas em volta · E09',
      acoes=[jul(x=0, z=-1.0, exp='nervoso', pose='encolhido')], cam=dict(p=[-.6, 1.3, 1.0, -.5, 1.3, .7], l=[0, 1.1, -1.0], fov=48))
plano(106, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C05 · um dia: andando (V10)',
      acoes=[H('jul', x=-4.4, z=-6, exp='determinado', walk=True, vz=-.8, look=1)], cam=dict(p=[-2, 1.2, -3.4, -2, 1.2, -4.0], l=[-4.4, 1.0, -6.5, -4.4, 1.0, -7.2], fov=50))
plano(108, env='rioS', luz='dia', fx=['nada'], ox=1, oz=-10, cena='CEN-132 · C23 vista de cima · cinco dias: nadando (V10)',
      acoes=[H('jul', x=1, y=-.55, z=-10, exp='esforco', look=-1)], cam=dict(p=[1.6, 5.5, -7.6, 1.5, 5, -8.2], l=[1, 0, -10], fov=48, roll=[0, 8]))
plano(110, env='rioS', luz='noite', fx=['noiteR'], cena='CEN-132 à noite · C02 push-in · dez dias: dormindo na margem (V10) · E17',
      acoes=[H('jul', x=-4.6, z=-8, exp='sono', pose='encolhido', look=1)], cam=dict(p=[-2.6, 1.0, -5.6, -3.2, .9, -6.6], l=[-4.6, 1.35, -8], fov=50))
plano(112, env='rioS', luz='alvorada', fx=['rioDia'], cena='CEN-132 na alvorada · C05 travelling · no décimo primeiro dia, ela segue (M02)',
      acoes=[H('jul', x=-4.4, z=-17, exp='determinado', walk=True, vz=-.8, look=1)], cam=dict(p=[-1.5, 1.4, -14, -1.6, 1.4, -15.5], l=[-4.4, 1.0, -17.5, -4.6, 1.0, -19.5], fov=50))
plano(116, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C19 grua em arco (V03) · o barco e a cabana aparecem na curva do rio · E13',
      acoes=[H('jul', x=-3.8, z=-20, exp='alivio', look=1)], cam=dict(p=[-2.2, 1.6, -16.8, -1.4, 3.2, -16], l=[-3.8, 1.2, -20, -6, 1.5, -27], fov=50))
plano(125, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C07 · trabalhadores chegam e veem a menina · E04',
      acoes=[H('jul', x=-3.7, z=-23.5, exp='alivio', look=-1), H('trab1', x=-4.7, z=-25.0, exp='espanto', look=1), H('trab2', x=-5.4, z=-24.2, exp='espanto', look=1), dict(p='trab1', exp='feliz', kw=129), dict(p='trab2', exp='feliz', kw=129)],
      cam=dict(p=[-2.2, 1.5, -20.2, -2.4, 1.48, -20.7], l=[-4.5, 1.1, -24.4], fov=50))
plano(132, env='rioS', luz='dia', fx=['rioDia'], cena='CEN-132 · C20 drone subindo (V05) · a menina que caiu do céu · E03',
      acoes=[H('jul', x=-3.7, z=-23.5, exp='feliz', look=-1), H('trab1', x=-4.7, z=-25.0, exp='feliz', look=1), H('trab2', x=-5.4, z=-24.2, exp='feliz', look=1)],
      cam=dict(p=[-3, 2.0, -20, 2, 18, -12], l=[-5, 1, -24, -4, 0, -40], fov=52))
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
