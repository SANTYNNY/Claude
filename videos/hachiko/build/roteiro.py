#!/usr/bin/env python3
"""Roteiro de 'O cachorro que esperou na estação' (roteiros/38-hachiko.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 54.36
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {9: '10', 12: '1924.', 14: 'Hachiko', 39: 'Hachiko', 65: 'Hachiko', 73: 'pra', 115: 'Hachiko'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
Y = .92   # altura da plataforma
def hachi(**k): return H('hachi', **dict(dict(x=-.6, y=Y, z=-1.0, s=.7, exp='neutro', look=-1), **k))
def prof(**k): return H('prof', **dict(dict(x=.4, y=Y, z=-1.4, exp='feliz'), **k))
plano(0, env='estacao', luz='dia', fx=['tremPassa'], cena='CEN-129 estação · C03 recuo (V03) · Hachiko sozinho na plataforma, o trem passando',
      acoes=[hachi(exp='neutro')], cam=dict(p=[.6, 1.7, .9, 1.2, 3.0, 4.0], l=[-.6, 1.3, -1.0, -1.2, 1.0, -4], fov=52))
plano(11, env='praca', luz='dia', fx=['limpa'], cena='CEN-130 praça da estação · C05 travelling (V17) · a estação de época, 1924', trans='flash',
      cam=dict(p=[-5, 2.0, 8, -1, 2.0, 8], l=[-3, 2.5, -12, 1, 2.5, -12], fov=54))
plano(13, env='praca', luz='dia', fx=['limpa'], cena='CEN-130 · C07 · o professor faz carinho, Hachiko balança o rabo · E03',
      acoes=[H('hachi', x=-.3, z=0, s=.7, exp='feliz', look=1), H('prof', x=.6, z=-.2, exp='feliz', pose='apontando', look=-1)], cam=dict(p=[.6, 1.4, 3.2, .4, 1.35, 2.8], l=[.1, 1.0, 0], fov=50))
plano(23, env='estacao', luz='dia', fx=['tremSai'], cena='CEN-129 · C05 travelling (V17) · o professor vai de trem; Hachiko olha o trem sair',
      acoes=[hachi(x=-.8, z=1.2, exp='neutro')], cam=dict(p=[1.4, 1.8, 3.4, 1.4, 1.8, 1.4], l=[-2, 1.4, 0, -2.6, 1.4, -4], fov=52))
plano(33, env='praca', luz='dia', fx=['dourado'], cena='CEN-130 · C05 · no fim da tarde ele trota até a estação (M02, V06)',
      acoes=[H('hachi', x=-2.6, z=1.0, s=.7, exp='feliz', walk=True, vx=1.2, look=1)], cam=dict(p=[-2.4, 1.1, 4.2, .9, 1.1, 4.2], l=[-2.0, .7, 1.0, 1.3, .7, 1.0], fov=52))
plano(44, env='estacao', luz='dia', fx=['fimTarde'], cena='CEN-129 · C24 por cima do ombro · esperando ele voltar',
      acoes=[hachi(x=-1.0, z=0, exp='neutro')], cam=dict(p=[-.3, 1.75, 1.6, -.35, 1.72, 1.4], l=[-4.4, 1.2, -10], fov=54))
plano(47, env='estacao', luz='dia', fx=['tremChega'], cena='CEN-129 · C16 lente aberta baixa · um dia, o trem chega (V04)',
      acoes=[hachi(x=-1.0, z=1.0, exp='feliz')], cam=dict(p=[-2.0, 1.1, 4.5, -2.2, 1.1, 4.2], l=[-4.4, 1.6, -6], fov=60))
plano(55, env='estacao', luz='dia', fx=['tremParado'], cena='CEN-129 · C24 · as pessoas descem, o professor não (M02)',
      acoes=[hachi(x=-.8, z=1.4, exp='feliz'), H('p1', x=-1.4, y=Y, z=-1.0, exp='neutro', walk=True, vz=.6), H('p2', x=-1.0, y=Y, z=-3.0, exp='neutro', walk=True, vz=.7), dict(p='hachi', exp='preocupado', kw=57)],
      cam=dict(p=[-.4, 1.6, 3.6, -.45, 1.58, 3.3], l=[-1.4, 1.3, -3], fov=52))
plano(59, env='estacao', luz='dia', fx=['chapeu'], cena='CEN-129 · C02 push-in lento · o banco vazio e o chapéu dele',
      cam=dict(p=[-.2, 1.75, -.9, .1, 1.7, -1.3], l=[.9, 1.35, -2.3], fov=50))
plano(64, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C25 close · Hachiko inclina a cabeça, não entende · E18 · V07',
      acoes=[hachi(x=-.8, z=0, exp='preocupado', inclina=True)], cam=dict(p=[.2, 1.5, 1.2, .15, 1.48, 1.0], l=[-.5, 1.35, 0], fov=44))
plano(68, env='praca', luz='dia', fx=['limpa'], cena='CEN-130 · C05 · no dia seguinte, ele volta (M02)',
      acoes=[H('hachi', x=2.5, z=0, s=.7, exp='neutro', walk=True, vx=-1.4, look=-1)], cam=dict(p=[3, 1.3, 4.2, -.5, 1.3, 4.2], l=[2.5, .8, 0, -1, .8, 0], fov=52))
plano(76, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C07 · e no outro (V10)',
      acoes=[hachi(x=-1.0, z=-.5, exp='neutro')], cam=dict(p=[1.0, 1.4, 2.0, .9, 1.38, 1.7], l=[-.8, 1.2, -.5], fov=50))
plano(79, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C23 vista de cima · e no outro (V10)',
      acoes=[hachi(x=-1.0, z=-.5, exp='neutro')], cam=dict(p=[-3.4, 4.2, 1.6, -3.2, 3.9, 1.2], l=[-1.0, .9, -.6], fov=46, roll=[0, 10]))
plano(82, env='estacao', luz='dia', fx=['sol'], cena='CEN-129 · C05 · com sol (V10)',
      acoes=[hachi(x=-1.0, z=-.5, exp='neutro')], cam=dict(p=[-.2, 1.2, 1.8, .2, 1.2, 1.8], l=[-1.0, 1.1, -.5], fov=50))
plano(84, env='estacao', luz='dia', fx=['chuva'], cena='CEN-129 · C05 · com chuva (V10) · FX chuva',
      acoes=[hachi(x=-1.0, z=-.5, exp='preocupado')], cam=dict(p=[.6, 1.3, 2.2, .3, 1.3, 2.2], l=[-1.0, 1.1, -.5], fov=50))
plano(86, env='estacao', luz='dia', fx=['neve'], cena='CEN-129 · C05 · com neve (V10) · FX neve',
      acoes=[hachi(x=-1.0, z=-.5, exp='neutro')], cam=dict(p=[-.8, 1.4, 2.4, -.4, 1.4, 2.4], l=[-1.0, 1.1, -.5], fov=50))
plano(88, env='estacao', luz='dia', fx=['relogio'], cena='CEN-129 · C02 push-in · o relógio sem números e o trem chegando: sempre na mesma hora',
      acoes=[hachi(x=-1.0, z=-.5, exp='feliz')], cam=dict(p=[-1.6, 1.9, -3.2, -1.3, 2.2, -4.0], l=[1.0, 3.0, -6], fov=50))
plano(94, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C05 travelling · as pessoas começam a reparar · E18 (M11)',
      acoes=[hachi(x=-1.0, z=-.5, exp='neutro'), H('p1', x=.2, y=Y, z=-1.6, exp='desconfiado', look=-1), H('p2', x=.6, y=Y, z=.4, exp='desconfiado', look=-1)], cam=dict(p=[1.6, 1.5, 3.0, -.4, 1.5, 3.0], l=[.4, 1.2, -.8, -.6, 1.2, -.8], fov=52))
plano(99, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C07 · o menino traz comida, a moça faz carinho · E03',
      acoes=[hachi(x=-1.0, z=-.5, exp='feliz'), H('p3', x=-.1, y=Y, z=-.6, s=.8, exp='feliz', pose='segurando', look=-1), H('p1', x=-1.6, y=Y, z=-1.3, exp='feliz', pose='apontando', look=1)], cam=dict(p=[.3, 1.4, 2.2, .2, 1.38, 1.9], l=[-.8, 1.1, -.7], fov=50))
plano(103, env='estacao', luz='dia', fx=['jornal'], cena='CEN-129 · C25 close · o jornal com a foto dele (sem letras legíveis) (V11)',
      cam=dict(p=[.2, 1.6, -.1, .25, 1.55, -.4], l=[.4, 1.35, -1.8], fov=46))
plano(108, env='estacao', luz='dia', fx=['semTrem'], cena='CEN-129 · C19 grua em arco · a multidão em volta, emocionada · E13',
      acoes=[hachi(x=-1.0, z=-.5, exp='feliz'), H('p1', x=-.1, y=Y, z=-1.4, exp='alivio', look=-1), H('p2', x=.3, y=Y, z=.3, exp='alivio', look=-1), H('p3', x=-.4, y=Y, z=.6, s=.8, exp='alivio', look=-1), H('prof', x=.9, y=Y, z=-.6, vis=False)],
      cam=dict(p=[0, 2.6, 3.2, 0, 2.6, 3.2], l=[-.5, 1.2, -.5], arc=[-25, 20], fov=52))
plano(114, env='estacao', luz='dia', fx=['fimTarde'], cena='CEN-129 ao entardecer · C02 push-in lento · Hachiko velho deitado na plataforma · E17',
      acoes=[H('hachiV', x=-1.0, y=Y, z=-.5, s=.7, exp='sono', look=-1, deita=True)], cam=dict(p=[.8, 1.6, 2.4, .5, 1.45, 1.6], l=[-.9, 1.1, -.5], fov=50))
plano(124, env='praca', luz='dia', fx=['dourado'], est=1, cena='CEN-130 · C05 travelling · hoje, na frente da estação, luz dourada',
      acoes=[H('estatua', x=0, y=1.1, z=-3, s=1.1, exp='neutro', look=1)], cam=dict(p=[-4, 2.0, 5, -1, 2.0, 4], l=[-2, 2.2, -10, 0, 1.6, -3], fov=52))
plano(130, env='praca', luz='dia', fx=['dourado'], est=1, cena='CEN-130 · C07 · a estátua de bronze dele',
      acoes=[H('estatua', x=0, y=1.1, z=-3, s=1.1, exp='neutro', look=1)], cam=dict(p=[.8, 1.6, -.6, .7, 1.6, -.9], l=[0, 1.6, -3], fov=46))
plano(134, env='praca', luz='dia', fx=['dourado'], est=1, cena='CEN-130 · C20 drone subindo (V03) · esperando até hoje',
      acoes=[H('estatua', x=0, y=1.1, z=-3, s=1.1, exp='neutro', look=1)], cam=dict(p=[.4, 1.8, 0, 1.0, 9, 6], l=[0, 1.5, -3, 0, 1, -6], fov=52))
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
