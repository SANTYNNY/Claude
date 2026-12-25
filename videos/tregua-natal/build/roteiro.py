#!/usr/bin/env python3
"""Roteiro de 'A trégua de Natal de 1914' (roteiros/45-tregua-de-natal-1914.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 52.51
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {4: 'Guerra…', 9: 'pra', 11: 'bola.', 41: 'velinhas.', 42: 'Arvorezinhas.', 43: 'E', 45: 'música:', 54: 'silêncio…', 99: 'bola…'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
G = 1.5   # chão da terra de ninguém
def tom(**k): return H('tom', **dict(dict(x=0, y=.4, z=-.45, exp='neutro', look=1), **k))
def karl(**k): return H('karl', **dict(dict(x=0, y=.4, z=-18.6, exp='feliz', look=-1), **k))
TN = 'noite'; TD = 'dia'
plano(0, env='terraD', luz=TD, fx=['bolaQ'], cena='CEN-149 · C16 lente aberta, câmera baixa (V02) · a bola de couro quica na neve (V09)', bx0=-.5, bx1=.5, cam=dict(p=[-.3, 1.7, -6.3, .3, 1.7, -6.5], l=[0, 1.9, -8], fov=60))
plano(5, env='terraD', luz=TD, fx=['bolaQ'], cena='CEN-149 · C07 (V07) · soldados dos dois lados frente a frente, sorrindo · E03',
      acoes=[H('s1', x=-.6, y=G, z=-8.6, exp='feliz', look=1), H('s2', x=.6, y=G, z=-8.8, exp='feliz', look=-1)], cam=dict(p=[0, 2.9, -5.0, 0, 2.85, -5.3], l=[0, 2.55, -8.7], fov=52))
plano(9, env='terraD', luz=TD, fx=['chute'], cena='CEN-149 · C05 travelling (V17) · o chute: a bola voa (V05)', ch=.2, bA=[-.8, -8.4], bB=[1.6, -9.0],
      acoes=[H('s1', x=-.8, y=G, z=-8.4, exp='feliz', look=1, pose='comemora'), H('s2', x=1.5, y=G, z=-9.0, exp='espanto', look=-1)], cam=dict(p=[-1.2, 2.7, -4.6, .2, 2.7, -4.8], l=[-.6, 2.4, -8.6, .8, 2.4, -8.8], fov=54))
plano(12, env='trinchN', luz=TN, fx=['velasT'], cena='CEN-148 · C20 drone (V05) · as duas trincheiras na noite de inverno, neve caindo', cam=dict(p=[2.5, 4.2, 3.5, 2.0, 5.5, 1.5], l=[0, 1.6, -9], fov=52))
plano(15, env='trinchN', luz=TN, fx=['limpa'], cena='CEN-148 · C04 descendo (V05) · Tom encolhido de frio na trincheira · E05',
      acoes=[tom(exp='preocupado', pose='encolhido')], cam=dict(p=[.9, 2.8, 2.2, .8, 2.0, 1.8], l=[0, 1.8, -.5, 0, 1.6, -.5], fov=50))
plano(22, env='trinchN', luz=TN, fx=['limpa'], cena='CEN-148 · C16 câmera baixa · a lama e as tábuas do chão',
      acoes=[tom(exp='preocupado', pose='encolhido')], cam=dict(p=[1.1, .3, 1.5, 1.0, .3, 1.3], l=[.2, .45, -.3], fov=58))
plano(24, env='trinchN', luz=TN, fx=['limpa'], cena='CEN-148 · C25 close (V04) · o frio · E05',
      acoes=[tom(exp='nervoso', pose='encolhido')], cam=dict(p=[.35, 2.05, .75, .32, 2.02, .55], l=[0, 1.95, -.45], fov=44))
plano(26, env='trinchN', luz=TN, fx=['limpa'], cena='CEN-148 · C02 push-in (V04) · por cima dos sacos de areia: o inimigo a poucos metros', cam=dict(p=[0, 2.2, .2, 0, 2.2, -1.6], l=[0, 1.9, -18], fov=46))
plano(31, env='trinchN', luz=TN, fx=['limpa'], cena='CEN-148 · C07 · Tom espia por cima do parapeito · E18',
      acoes=[tom(y=.6, exp='desconfiado', look=-1)], cam=dict(p=[.5, 2.45, -2.5, .45, 2.42, -2.3], l=[0, 2.25, -.45], fov=46))
plano(35, env='trinchN', luz=TN, fx=['velas'], cena='CEN-148 · C05 travelling (V17) · do outro lado, velinhas acendem uma a uma (V11)', v0=.15, vd=.16, cam=dict(p=[-3, 2.4, -14.6, 3, 2.4, -14.6], l=[-3, 1.95, -18, 3, 1.95, -18], fov=48))
plano(42, env='trinchN', luz=TN, fx=['velasT'], cena='CEN-148 · C25 close · uma arvorezinha com luzinhas', cam=dict(p=[-6.1, 2.2, -16.9, -6.15, 2.15, -17.1], l=[-6.25, 2.1, -17.95], fov=40))
plano(43, env='trinchN', luz=TN, fx=['cantam'], cena='CEN-148 · C07 (V07) · Karl canta Noite Feliz, notas no ar · E03', canta='karl',
      acoes=[karl(exp='feliz', pose='parado')], cam=dict(p=[.5, 2.35, -16.3, .45, 2.32, -16.6], l=[0, 2.2, -18.6], fov=48))
plano(48, env='trinchN', luz=TN, fx=['velasT'], cena='CEN-148 · C02 push-in · Tom escuta em silêncio · E18',
      acoes=[tom(exp='desconfiado')], cam=dict(p=[.4, 2.0, 1.9, .3, 2.0, 1.3], l=[0, 1.9, -.45], fov=48))
plano(55, env='trinchN', luz=TN, fx=['cantam'], cena='CEN-148 · C24 por cima do ombro (V07) · Tom e os colegas cantam de volta · E13', canta='tom',
      acoes=[tom(exp='alivio'), H('s1', x=-1.0, y=.4, z=-.4, exp='alivio', look=1), H('s3', x=1.0, y=.4, z=-.4, exp='alivio', look=-1)], cam=dict(p=[.2, 2.25, 1.9, .1, 2.2, 1.6], l=[0, 2.0, -.45], fov=54))
plano(59, env='terraD', luz=TD, fx=['limpa'], trans='flash', cena='CEN-149 · C20 drone (V05) · no dia seguinte, a terra de ninguém coberta de neve', cam=dict(p=[-3, 6, 4, -2, 7.5, 2], l=[0, 1.5, -9], fov=52))
plano(62, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C02 push-in · um soldado sobe com as mãos levantadas, sem arma (V04) · E15',
      acoes=[karl(y=.4, z=-18.8, exp='determinado', pose='erguendo'), dict(p='karl', y2=G, dy2=.9, kw=64)], cam=dict(p=[.6, 2.8, -13.5, .5, 2.7, -14.6], l=[0, 2.6, -18.6], fov=48))
plano(68, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C05 travelling (V17) · ele anda pela neve (M02, V05)',
      acoes=[karl(y=G, z=-16.2, exp='determinado', pose='erguendo', walk=True, vz=1.1)], cam=dict(p=[2.2, 2.9, -12, 2.0, 2.9, -10.4], l=[0, 2.5, -16, 0, 2.5, -14.4], fov=50))
plano(73, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C25 close (V04) · ninguém atirou: Tom olha, sem acreditar · E04',
      acoes=[tom(y=.6, exp='espanto', look=-1)], cam=dict(p=[.3, 2.45, -2.3, .28, 2.43, -2.05], l=[0, 2.3, -.45], fov=44))
plano(75, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C20 drone · os dois lados vão saindo e se encontram no meio (M02, V05)',
      acoes=[H('s1', x=-1.4, y=G, z=-5.5, walk=True, vz=-.8, look=1), H('s3', x=-.4, y=G, z=-5.0, walk=True, vz=-.8, look=1), H('s2', x=.6, y=G, z=-12.5, walk=True, vz=.8, look=-1), H('s4', x=1.5, y=G, z=-13.0, walk=True, vz=.8, look=-1)],
      cam=dict(p=[.3, 4.2, -1.8, .2, 4.6, -2.6], l=[0, 1.7, -10], fov=54))
plano(82, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C19 grua em arco (V03) · Tom e Karl apertam as mãos · E03',
      acoes=[H('tom', x=-.5, y=G, z=-9, exp='feliz', look=1, pose='apontando'), H('karl', x=.5, y=G, z=-9, exp='feliz', look=-1, pose='apontando')], cam=dict(p=[0, 2.9, -6.6, 0, 2.9, -6.6], l=[0, 2.6, -9], arc=[-20, 18], fov=48))
plano(85, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C07 · trocam chocolate · E03',
      acoes=[H('tom', x=-.45, y=G, z=-9, exp='feliz', look=1, pose='segurando', prop='choco'), H('karl', x=.45, y=G, z=-9, exp='feliz', look=-1)], cam=dict(p=[0, 2.9, -6.6, 0, 2.88, -6.85], l=[0, 2.6, -9], fov=50))
plano(88, env='terraD', luz=TD, fx=['limpa'], cena='CEN-149 · C25 close · e botões da farda · E03',
      acoes=[H('karl', x=.45, y=G, z=-9, exp='feliz', look=-1, pose='segurando'), H('tom', x=-.45, y=G, z=-9, exp='feliz', look=1)], cam=dict(p=[.4, 3.0, -7.3, .38, 2.98, -7.5], l=[.35, 2.85, -9], fov=46))
plano(91, env='terraD', luz=TD, fx=['bolaQ'], cena='CEN-149 · C11 (V04) · em alguns lugares, alguém aparece com uma bola · E03',
      acoes=[H('s3', x=-.6, y=G, z=-8.2, exp='feliz', look=1, pose='comemora'), H('s2', x=.7, y=G, z=-8.8, exp='espanto', look=-1)], cam=dict(p=[0, 2.7, -4.8, 0, 2.7, -5.2], l=[0, 2.4, -8.5], fov=54))
plano(100, env='terraD', luz=TD, fx=['jogo'], cena='CEN-149 · C05 travelling (V17) · futebol no meio da guerra: todos correm e riem (M03, V06)',
      acoes=[H('tom', x=-1.6, y=G, z=-8.2, exp='feliz', walk=True, vx=.6, look=1), H('karl', x=1.6, y=G, z=-8.8, exp='feliz', walk=True, vx=-.6, look=-1), H('s1', x=-2.6, y=G, z=-9.6, exp='feliz', walk=True, vx=.4, look=1), H('s4', x=2.6, y=G, z=-7.6, exp='feliz', walk=True, vx=-.4, look=-1)],
      cam=dict(p=[-1.4, 3.0, -3.4, .6, 3.0, -3.6], l=[-.6, 2.2, -8.6, .5, 2.2, -8.6], fov=58))
plano(107, env='terraD', luz=TD, fx=['bolaParada'], cena='CEN-149 · C02 push-in (V04) · no ano seguinte, proibiram: a bola parada na neve, vento', cam=dict(p=[1.0, 2.2, -6.2, .8, 2.05, -6.9], l=[.3, 1.65, -8.4], fov=50))
plano(113, env='trinchN', luz=TN, fx=['velasT'], cena='CEN-148 · C20 drone subindo (V03) · céu estrelado sobre as duas trincheiras com velinhas', cam=dict(p=[0, 2.6, -2, 0, 9, 3], l=[0, 1.8, -12], fov=52))
plano(117, env='trinchN', luz=TN, fx=['velasT'], cena='CEN-148 · C03 recuo (V03) · a guerra parou sozinha', cam=dict(p=[-2, 2.4, -14.5, -2.5, 3.6, -10], l=[-2, 2.0, -18], fov=50))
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
