#!/usr/bin/env python3
"""Roteiro de 'O homem que plantou uma floresta' (roteiros/31-floresta.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 51.80
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {13: '1979.', 21: '16', 70: '30', 107: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def men(**k): return H('jmen', **dict(dict(x=-.6, z=-1.3, exp='neutro'), **k))
def jad(**k): return H('jad', **dict(dict(x=-.4, z=-1.5, exp='feliz'), **k))
plano(0, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C20 drone (V03) · a floresta enorme no meio do rio',
      cam=dict(p=[30, 34, 30, 24, 30, 22], l=[0, 0, -20], fov=50))
plano(6, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C03 recuo (V03) · Jadav adulto pequenininho na clareira, acenando · E03',
      acoes=[jad(x=0, z=-2.0, pose='acenando')], cam=dict(p=[.3, 1.4, 1.2, .8, 4.5, 5.5], l=[0, 1.0, -2.0], fov=52))
plano(7, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C19 grua em arco · do alto, maior que um parque de cidade grande',
      cam=dict(p=[0, 60, 30, 0, 60, 30], l=[0, 0, -20], arc=[-20, 15], fov=55))
plano(12, env='areia', luz='dia', fx=['limpa'], cena='CEN-109 banco de areia · C05 travelling (V17) · areia, rio, nenhuma árvore', trans='flash',
      cam=dict(p=[-5, 1.8, 3, -1, 1.8, 3], l=[-4, .8, -6, 0, .8, -6], fov=54))
plano(14, env='areia', luz='dia', fx=['vazante'], cena='CEN-109 · C02 push-in · a água da enchente baixando (V05)',
      cam=dict(p=[2, 3.2, 5, 1.6, 2.6, 3.6], l=[0, 0, -4], fov=52))
plano(18, env='areia', luz='dia', fx=['limpa'], cena='CEN-109 · C07 · Jadav, 16 anos · E01',
      acoes=[men(exp='neutro', look=1)], cam=dict(p=[.8, 1.3, 1.6, .6, 1.25, 1.2], l=[-.5, 1.0, -1.3], fov=52))
plano(25, env='areia', luz='dia', fx=['cobras'], cena='CEN-109 · C16 lente aberta baixa · as cobras sem vida na areia, Jadav triste · E05 · FX calor',
      acoes=[men(x=-1.2, z=-2.6, exp='preocupado', look=1)], cam=dict(p=[.9, .5, .6, .7, .55, .3], l=[-.3, .35, -1.6], fov=58))
plano(35, env='areia', luz='dia', fx=['limpa'], cena='CEN-109 · C20 drone subindo (V05) · nenhuma árvore em volta',
      acoes=[men(exp='preocupado')], cam=dict(p=[0, 1.6, 2.2, 0, 7, 6], l=[-.5, .8, -1.3, 0, 0, -6], fov=54))
plano(39, env='areia', luz='dia', fx=['calor'], cena='CEN-109 · C22 · o sol forte e o ar tremendo de calor',
      cam=dict(p=[-.6, .9, 2.0, -.4, 1.0, 1.6], l=[6, 14, -30], fov=54, roll=[0, -5]))
plano(43, env='areia', luz='dia', fx=['cobras'], cena='CEN-109 · C25 close · Jadav chora · E05',
      acoes=[men(exp='nervoso', pose='encolhido', look=1)], cam=dict(p=[.3, 1.75, .5, .25, 1.73, .3], l=[-.6, 1.68, -1.3], fov=46))
plano(46, env='areia', luz='dia', fx=['limpa'], cena='CEN-109 · C11 · ele decide fazer alguma coisa · E15 · M punho',
      acoes=[men(exp='determinado', pose='punho', look=1)], cam=dict(p=[1.2, .8, 1.2, .9, 1.0, .9], l=[-.6, 1.3, -1.3], fov=50))
plano(50, env='areia', luz='dia', fx=['muda1'], cena='CEN-109 · C25 close baixo · a primeira muda de bambu (V11)',
      acoes=[men(x=-.1, z=-1.3, exp='determinado', pose='segurando', look=1)], cam=dict(p=[1.3, .35, .2, 1.1, .32, -.1], l=[.4, .3, -1.0], fov=46))
plano(58, env='areia', luz='dia', fx=['mudas'], n0=1, n1=4, cena='CEN-109 · C05 travelling · no dia seguinte, mais mudas (V11)',
      acoes=[men(x=-.9, s=.85, exp='feliz', pose='segurando', look=1)], cam=dict(p=[-1.6, 1.2, 2.0, .6, 1.2, 2.0], l=[-.6, .6, -1.2, .6, .6, -1.2], fov=52))
plano(63, env='areia', luz='dia', fx=['mudas'], n0=4, n1=9, cena='CEN-109 · C07 · e no outro, e no outro: o menino cresce a cada corte (V10)',
      acoes=[men(x=-1.0, s=.92, exp='feliz', look=1), dict(p='jmen', s=1.0, exp='determinado', pose='segurando', kw=66)], cam=dict(p=[1.6, 1.4, 2.4, 1.4, 1.4, 2.1], l=[-.2, .7, -1.2], fov=52))
plano(69, env='areia', luz='dia', fx=['cresce'], cena='CEN-109 · C19 grua em arco · 30 anos: o sol gira e as árvores sobem do chão (V05)',
      cam=dict(p=[0, 4.5, 9, 0, 4.5, 9], l=[0, 1.0, -4], arc=[-25, 25], fov=56))
plano(77, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C17 primeiro plano desfocado · Jadav cuida das plantas, sozinho · E03',
      acoes=[jad(x=.3, z=-1.6, pose='segurando', look=1)], cam=dict(p=[-1.4, 1.2, .6, -1.1, 1.2, .3], l=[.2, 1.0, -1.6], fov=50, foco=2.4))
plano(80, env='barco', luz='dia', fx=['limpa'], cena='CEN-111 rio de barco · C05 travelling (V17) · o fotógrafo passa de barco',
      acoes=[H('foto', x=.7, y=.3, z=-1.6, s=.8, exp='neutro', look=-1)], cam=dict(p=[3.8, 1.5, 3.5, 3.6, 1.5, 1.5], l=[.6, .8, -1.2, .4, .8, -2.0], fov=52))
plano(87, env='barco', luz='dia', fx=['limpa'], cena='CEN-111 · C24 por cima do ombro · ele baixa a câmera em choque · E04',
      acoes=[H('foto', x=.7, y=.3, z=-1.6, s=.8, exp='neutro', look=-1), dict(p='foto', exp='choque', kw=89)], cam=dict(p=[1.9, 1.95, -.9, 1.8, 1.9, -1.1], l=[-6, 2.2, -6], fov=56))
plano(91, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C19 grua em arco · a borda da floresta encontra o rio (onde antes era areia)',
      cam=dict(p=[34, 4, 20, 34, 4, 20], l=[20, 3, -8], arc=[-14, 10], fov=52))
plano(96, env='floresta', luz='dia', fx=['bicho'], bicho='elefante', cena='CEN-110 · C17 primeiro plano desfocado · um elefante aparece entre as folhas (V11)',
      cam=dict(p=[.4, 1.4, 2.4, .2, 1.4, 2.1], l=[-1.2, 1.2, -4.2], fov=50, foco=6))
plano(101, env='floresta', luz='dia', fx=['bicho'], bicho='rino', cena='CEN-110 · C07 · um rinoceronte (V11)',
      cam=dict(p=[1.6, .8, -.6, 1.5, .8, -.9], l=[1.0, .6, -3.2], fov=52))
plano(102, env='floresta', luz='dia', fx=['bicho'], bicho='tigre', cena='CEN-110 · C25 close · até um tigre (V11)',
      cam=dict(p=[-1.8, .8, 1.0, -1.6, .8, .7], l=[-.6, .7, -2.6], fov=48))
plano(104, env='floresta', luz='dia', fx=['bichos'], cena='CEN-110 · C05 travelling · os bichos voltaram: elefante, veado e pássaros',
      cam=dict(p=[-2.5, 1.6, 2.6, 1.5, 1.6, 2.6], l=[-1.5, 1.2, -4, 1.5, 1.2, -4], fov=54))
plano(114, env='floresta', luz='dia', fx=['plantaF'], cena='CEN-110 · C07 · Jadav planta mais uma muda, sorrindo · E03',
      acoes=[jad(x=-.2, z=-1.3, pose='segurando', look=1)], cam=dict(p=[1.3, 1.1, 1.0, 1.1, 1.05, .8], l=[.2, .7, -1.3], fov=50))
plano(117, env='floresta', luz='dia', fx=['limpa'], cena='CEN-110 · C21 grua subindo (V04) · pela copa até o céu · E03',
      acoes=[jad(x=0, z=-1.6, pose='acenando')], cam=dict(p=[.4, 1.3, 1.4, .8, 16, 8], l=[0, 1.0, -1.6, 0, 2, -14], fov=54))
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
