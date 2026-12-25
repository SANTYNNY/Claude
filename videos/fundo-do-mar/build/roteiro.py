#!/usr/bin/env python3
"""Roteiro de '3 dias no fundo do mar' (roteiros/42-tres-dias-no-fundo-do-mar.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 57.39
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {14: '2013.', 52: '30', 133: 'Sessenta', 135: 'debaixo', 142: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def har(**k): return H('harrison', **dict(dict(x=0, z=-1.2, exp='neutro'), **k))
HB = dict(x=.95, y=1.05, z=-.45, s=.75)   # Harrison com a cabeça na bolha de ar
def hb(**k): return H('harrison', **dict(HB, **k))
plano(0, env='fundo', luz='noite', fx=['silencio'], cena='CEN-141 fundo do mar · C04 descendo (V05) · o barco virado na areia',
      cam=dict(p=[2.5, 7.0, 3.0, 2.0, 2.6, 1.2], l=[.5, 3.0, -7, .5, 1.2, -7], fov=50))
plano(10, env='amanhecer', luz='alvorada', fx=['limpa'], cena='CEN-145 mar ao amanhecer · C11 · Harrison sai da água puxando o ar · E13', trans='flash',
      acoes=[H('harrison', x=0, y=-1.7, z=-1.5, exp='alivio'), dict(p='harrison', y2=-.9, dy2=.5, kw=11)], cam=dict(p=[.3, .6, 1.6, .2, .7, 1.2], l=[0, .4, -1.5], fov=50))
plano(13, env='tempestade', luz='noite', fx=['calmo'], amp=.35, cena='CEN-139 · C20 drone (V05) · o rebocador no mar à noite',
      cam=dict(p=[8, 5, 6, 7, 6, 3], l=[0, 1, -4], fov=50))
plano(15, env='cabineF', luz='interiorDia', fx=['seca'], cena='CEN-140 cabine de pé · C07 · Harrison, o cozinheiro, com o garfo · E03',
      acoes=[har(exp='feliz', pose='segurando', prop='garfo')], cam=dict(p=[.2, 1.4, 1.6, .1, 1.35, 1.2], l=[0, 1.0, -1.2], fov=56))
plano(22, env='tempestade', luz='noite', fx=['madrugada'], amp=1, raios=1, cena='CEN-139 · C05 travelling (V17) · madrugada, chuva e raios',
      cam=dict(p=[-6, 2.2, 4, -3, 2.0, 5], l=[0, 1.2, -4], fov=52))
plano(24, env='cabineF', luz='interiorDia', fx=['seca'], cena='CEN-140 · C24 por cima do ombro · Harrison na pia (banheiro) · E09',
      acoes=[har(x=.9, z=-.6, exp='sono', look=1)], cam=dict(p=[-.6, 1.5, .9, -.5, 1.45, .6], l=[1.4, 1.2, -.9], fov=54))
plano(28, env='tempestade', luz='noite', fx=['ondaG'], amp=1.2, raios=1, onda=8, cena='CEN-139 · C21 holandesa · a onda gigante cresce (V04) + raios',
      cam=dict(p=[10, 1.4, -1.5, 9, 1.8, -1.0], l=[0, 2.6, -8], fov=54, roll=[0, -8]))
plano(32, env='tempestade', luz='noite', fx=['vira'], amp=1.2, raios=1, viraT=1, cena='CEN-139 · C07 · o rebocador vira de ponta-cabeça (V08)', tremor=[.5, .8],
      cam=dict(p=[-5, 2.6, 4, -4.4, 2.2, 3.4], l=[0, .8, -4], fov=50, roll=[0, 6]))
plano(38, env='cabineF', luz='interiorDia', fx=['enche'], cena='CEN-140 · C21 · a cabine gira e a água entra de uma vez · E04', tremor=[.05, .8],
      acoes=[har(x=-.2, z=-.8, exp='choque', pose='encolhido')], cam=dict(p=[.4, 1.6, 1.6, .3, 1.5, 1.3], l=[0, 1.0, -1.2], fov=58, roll=[0, -10]))
plano(44, env='fundo', luz='noite', fx=['afunda'], cena='CEN-141 · C04 acompanhando (V05) · o barco afunda, bolhas subindo',
      cam=dict(p=[4, 9, 4, 3.6, 6, 3.6], l=[.5, 11, -7, .5, 6.5, -7], fov=52))
plano(49, env='fundo', luz='noite', fx=['pousa'], cena='CEN-141 · C16 lente aberta de baixo · o barco pousa a 30 m (V08) + nuvem de areia', tremor=[1.1, .5],
      cam=dict(p=[-3.0, .4, -.5, -2.6, .5, -.9], l=[.5, 1.6, -7], fov=60))
plano(56, env='cabineF', luz='interiorDia', fx=['afundada'], cena='CEN-140 de ponta-cabeça · C02 push-in · cabine alagada, Harrison procura · E15',
      acoes=[hb(x=.2, z=-1.4, exp='determinado', look=1)], cam=dict(p=[-.2, 2.3, 1.6, -.2, 2.25, 1.0], l=[.3, 1.8, -1.2], fov=56))
plano(62, env='cabineF', luz='interiorDia', fx=['bolhaAr'], cena='CEN-140 · C07 · o cantinho com a bolha de ar brilhando',
      cam=dict(p=[-.4, 2.25, 1.3, -.2, 2.2, 1.0], l=[1.0, 2.25, -.6], fov=52))
plano(72, env='cabineF', luz='interiorDia', fx=['bolhaAr'], cena='CEN-140 · C11 · ele enfia a cabeça na bolha e respira (V04) · E13',
      acoes=[hb(y=.3, exp='preocupado'), dict(p='harrison', y2=1.05, dy2=.5, exp='alivio', kw=74)], cam=dict(p=[-.3, 2.2, 1.2, -.2, 2.25, .9], l=[.95, 2.1, -.45], fov=50))
plano(79, env='cabineF', luz='noite', fx=['escuro'], cena='CEN-140 no escuro · C02 push-in lento · só o rosto iluminado · E05',
      acoes=[hb(exp='preocupado')], cam=dict(p=[.2, 2.3, 1.1, .4, 2.3, .6], l=[.95, 2.2, -.45], fov=46))
plano(84, env='fundo', luz='noite', fx=['silencio'], cena='CEN-141 · C03 recuo (V03) · lá fora, só o barulho do mar',
      cam=dict(p=[3.5, 2.4, 0, 5.5, 3.0, 3.5], l=[.5, 1.2, -7], fov=50))
plano(90, env='cabineF', luz='noite', fx=['escuro'], cena='CEN-140 · C24 · sem comida, sem saber · E05',
      acoes=[hb(exp='tedio')], cam=dict(p=[1.35, 2.4, .9, 1.3, 2.35, .7], l=[.95, 2.2, -.45], fov=48))
plano(97, env='cabineF', luz='noite', fx=['escuro'], cena='CEN-140 · C07 · um dia: olhos fechados · E17',
      acoes=[hb(exp='sono')], cam=dict(p=[.1, 2.3, .8, .15, 2.3, .65], l=[.95, 2.2, -.45], fov=46))
plano(99, env='cabineF', luz='noite', fx=['escuro'], cena='CEN-140 · C21 · dois dias: tremendo de frio · E05',
      acoes=[hb(exp='nervoso')], cam=dict(p=[1.6, 2.2, .9, 1.5, 2.2, .7], l=[.95, 2.2, -.45], fov=46, roll=[4, -4]))
plano(101, env='fundo', luz='noite', fx=['lanternaLonge'], cena='CEN-141 · C02 push-in · no terceiro dia, uma luz ao longe',
      cam=dict(p=[1.6, 2.4, -.2, .8, 2.4, -1.4], l=[-5, 2.0, -11], fov=50))
plano(106, env='cabineF', luz='noite', fx=['luzAgua'], cena='CEN-140 · C24 por cima do ombro · uma luz se mexendo na água · E18',
      acoes=[hb(exp='desconfiado', look=-1)], cam=dict(p=[1.6, 2.55, .5, 1.5, 2.5, .3], l=[-.4, 1.6, -1.8], fov=54))
plano(114, env='fundo', luz='noite', fx=['mergLuz'], cena='CEN-141 · C05 travelling (V17) · o mergulhador nada até o barco (M02)',
      acoes=[H('merg', x=-4, y=1.6, z=-4.5, exp='determinado', float=True, vx=1.4)], cam=dict(p=[-4, 2.2, -.5, -1.5, 2.0, -.5], l=[-4, 2, -5, -1, 1.8, -5], fov=50))
plano(117, env='cabineF', luz='noite', fx=['resgate'], cena='CEN-140 · C07 · Harrison estica a mão para a luz · E15',
      acoes=[hb(exp='determinado', pose='apontando', look=-1)], cam=dict(p=[.2, 2.3, 1.2, .1, 2.3, 1.0], l=[.8, 2.0, -.5], fov=50))
plano(122, env='fundo', luz='noite', fx=['mergLuz'], cena='CEN-141 · C07 · o mergulhador leva um susto e pula (V08 → V09) · E04',
      acoes=[H('merg', x=-.6, y=1.6, z=-4.6, exp='determinado', float=True), dict(p='merg', exp='choque', pose='encolhido', y2=2.1, dy2=.35, cv='V09', kw=124)],
      cam=dict(p=[-2.4, 2.0, -1.8, -2.1, 2.0, -2.2], l=[-.6, 2.4, -4.6], fov=50), tremor=[.6, .3])
plano(128, env='cabineF', luz='noite', fx=['resgate'], cena='CEN-140 · C16 · os dois na bolha, o rosto iluminado pela lanterna · E13',
      acoes=[hb(exp='alivio'), H('merg', x=.2, y=1.05, z=-.2, s=.75, exp='feliz', look=1)], cam=dict(p=[.5, 2.35, 1.4, .55, 2.3, 1.1], l=[.55, 2.1, -.35], fov=54))
plano(133, env='fundo', luz='noite', fx=['sobem'], cena='CEN-141 · C21 grua acompanhando (V05) · os dois sobem rumo à luz',
      acoes=[H('harrison', x=0, y=.8, z=-3.2, exp='alivio', float=True, vy=1.0), H('merg', x=.7, y=.8, z=-3.4, exp='feliz', float=True, vy=1.0)],
      cam=dict(p=[2.2, 1.0, .5, 2.2, 4.0, .8], l=[.3, 1.8, -3.3, .3, 4.0, -3.3], fov=52))
plano(139, env='amanhecer', luz='alvorada', fx=['limpa'], cena='CEN-145 · C19 grua subindo (V04) · ele volta à superfície, o sol nascendo · E03',
      acoes=[H('harrison', x=0, y=-1.0, z=-1.5, exp='feliz', pose='acenando')], cam=dict(p=[.4, .7, 1.5, .8, 3.2, 3.2], l=[0, .6, -1.5, 2, 2.5, -30], fov=52))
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
