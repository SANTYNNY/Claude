#!/usr/bin/env python3
"""Roteiro de 'Por que o avião apaga as luzes no pouso' (roteiros/36-luz-apagada-no-pouso.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 35.79
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {14: 'pra', 30: 'pro', 42: 'pra', 77: 'pro', 87: 'pra', 91: 'pra', 98: 'pra'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
LIA = dict(x=-1.25, y=-.42, z=-.88)
def lia(**k): return H('lia', **dict(LIA, **k))
P1 = lambda **k: H('pas1', **dict(dict(x=1.2, y=-.42, z=-1.8), **k))
P2 = lambda **k: H('pas2', **dict(dict(x=-1.2, y=-.42, z=-2.9), **k))
CLOSE = dict(p=[-.6, 1.35, -2.4, -.75, 1.35, -2.15], l=[-1.45, 1.15, -.7], fov=50)
plano(0, env='ceuNoite', luz='noite', fx=['limpa'], cena='CEN-120 noite · C20 drone (V03) · o avião desce sobre a cidade acesa',
      cam=dict(p=[22, 8, 26, 16, 4, 20], l=[0, 0, 0, 1, -1, 0], fov=46))
plano(8, env='cabine', luz='interiorDia', fx=['apaga'], apT=rel(9, 8), cena='CEN-103 · C07 · as luzes se apagam (V04) · E16',
      acoes=[lia(exp='neutro', look=-1), P1(exp='tedio'), dict(p='lia', exp='espanto', look=0, kw=9)],
      cam=dict(p=[-.55, 1.4, -2.6, -.7, 1.4, -2.4], l=[-1.4, 1.15, -.6], fov=52))
plano(12, env='cabineN', luz='noite', fx=['meiaN'], cena='CEN-103 noite · C24 · Lia aponta pro teto, desconfiada · E18 · M apontar (V10)',
      acoes=[lia(exp='desconfiado', pose='apontando')], cam=dict(p=[.1, 1.5, -2.2, -.1, 1.45, -2.0], l=[-1.3, 1.4, -.8], fov=52))
plano(17, env='cabineN', luz='noite', fx=['meiaN'], cena='CEN-103 noite · C08 mergulho no olho (V02)',
      acoes=[lia(exp='desconfiado', look=0)], cam=dict(p=[-.9, 1.3, -1.9, -1.2, 1.32, -1.15], l=[-1.25, 1.3, -.88], fov=50), trans='flash')
plano(23, env='olho', luz='noite', fx=['claroEscuro'], apT=rel(32, 23), cena='CEN-126 olho · C02 push-in · a lâmpada apaga · claro → escuro',
      cam=dict(p=[.9, 1.6, 2.6, .5, 1.4, 1.8], l=[0, 1.2, -1.5], fov=46))
plano(33, env='olho', luz='noite', fx=['cego'], cena='CEN-126 · C21 holandesa · o olho procura no escuro',
      cam=dict(p=[-.8, 1.0, 1.9, -.6, 1.1, 1.6], l=[0, 1.2, -1.5], fov=46, roll=[-6, 4]))
plano(38, env='olho', luz='noite', fx=['pupila'], cena='CEN-126 · C02 push-in lento · a pupila abre devagar (V05)',
      cam=dict(p=[0, 1.25, 1.8, 0, 1.22, 1.0], l=[0, 1.2, -1.5], fov=44))
plano(45, env='cabine', luz='interiorDia', fx=['limpa'], tremor=[.9, 1.6], cena='CEN-103 · C05 travelling (V17) · o avião treme no pouso · E04 coro (M11)',
      acoes=[lia(exp='preocupado'), P1(exp='preocupado'), P2(exp='nervoso'), dict(p='lia', exp='choque', kw=49), dict(p='pas1', exp='choque', kw=49), dict(p='pas2', exp='choque', kw=49)],
      cam=dict(p=[.4, 1.55, -4.4, -.1, 1.55, -4.2], l=[0, 1.1, -.5, -.3, 1.1, -.5], fov=54))
plano(52, env='cabine', luz='interiorDia', fx=['escuro'], apT=rel(55, 52), cena='CEN-103 · C07 · as luzes caem de vez (piscam) · E04',
      acoes=[lia(exp='choque'), P1(exp='choque')], cam=dict(p=[-.2, 1.45, -2.5, -.35, 1.45, -2.3], l=[-.5, 1.15, -.8], fov=54))
plano(56, env='cabineN', luz='noite', fx=['breuN'], cena='CEN-103 no escuro · C21 holandesa · só os olhos procurando a saída · E14',
      acoes=[lia(exp='nervoso', look=-1), P1(exp='nervoso', look=1), P2(exp='nervoso', look=-1)],
      cam=dict(p=[-.2, 1.5, -3.0, -.35, 1.5, -2.7], l=[-.9, 1.1, -.9], fov=56, roll=[5, -3]))
plano(61, env='cabineN', luz='noite', fx=['dimN'], cena='CEN-103 noite · C05 travelling · o comissário escurece a cabine, a faixa do chão acende (V11)',
      acoes=[H('comis', x=0, z=-2.2, exp='feliz', pose='botao'), lia(exp='neutro'), P1(exp='neutro'), P2(exp='neutro')],
      cam=dict(p=[.5, 1.5, -5.0, 0, 1.5, -4.6], l=[0, 1.0, -1.2, -.2, 1.0, -1.2], fov=52))
plano(68, env='cabineN', luz='noite', fx=['chaoN'], cena='CEN-103 noite · C04 descendo + C05 · a trilha de luz no chão leva às saídas',
      cam=dict(p=[0, .7, 1.2, 0, .45, -.8], l=[0, .05, -6], fov=50))
plano(72, env='olho', luz='noite', fx=['pronto'], cena='CEN-126 · C19 grua em arco · a pupila já aberta, pronta pro escuro',
      cam=dict(p=[0, 1.3, 2.4, 0, 1.3, 2.4], l=[0, 1.2, -1.5], arc=[-18, 14], fov=44))
plano(80, env='cabineN', luz='noite', fx=['persiana'], abT=rel(88, 80), cena='CEN-103 noite · C24 por cima do ombro · Lia abre a persiana (V04)',
      acoes=[lia(exp='neutro', look=-1, pose='segurando')], cam=dict(p=[-.3, 1.45, -2.0, -.5, 1.42, -1.8], l=[-1.7, 1.3, -.8], fov=50))
plano(91, env='cabineN', luz='noite', fx=['janN'], cena='CEN-103 noite · C25 close · lá fora, as luzes da pista e da cidade',
      cam=dict(p=[-.85, 1.32, -.7, -1.25, 1.3, -.78], l=[-1.85, 1.28, -.8], fov=50))
plano(102, env='cabineN', luz='noite', fx=['janN'], cena='CEN-103 noite · C03 recuo · Lia e o vizinho, nada romântico · E02',
      acoes=[lia(exp='deboche'), P1(exp='desconfiado', look=-1)], cam=dict(p=[-.5, 1.45, -2.4, -.1, 1.55, -3.0], l=[-.3, 1.1, -1.2], fov=52))
plano(106, env='ceuNoite', luz='noite', fx=['limpa'], cena='CEN-120 noite · C20 drone (V03) · o avião desce em direção à pista iluminada',
      cam=dict(p=[-16, 4, 22, -22, 9, 30], l=[0, -2, 0, 6, -10, -20], fov=46))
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
