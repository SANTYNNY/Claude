#!/usr/bin/env python3
"""Roteiro de 'O homem da montanha' (roteiros/34-homem-da-montanha.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 57.97
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {16: '60.', 18: 'Dashrath', 90: '22', 110: '110'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
def dash(**k): return H('dash', **dict(dict(x=.4, z=1.2, exp='neutro'), **k))
def velho(**k): return H('dashV', **dict(dict(x=.4, z=1.2, exp='neutro'), **k))
F = lambda a: -2 - 12 * a   # frente do paredão
def bate(a, **k): return dict(dict(x=-.55, z=F(a) + .9, pose='segurando', prop='martelo', look=1), **k)
VIZ = [H('viz1', x=-2.2, z=5.0), H('viz2', x=-1.0, z=5.6), H('viz3', x=.3, z=5.2)]
def viz(**e): return [dict(a, **e) for a in VIZ]
plano(0, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-123 · C20 drone descendo (V03) · a montanha cortada ao meio',
      cam=dict(p=[14, 34, 18, 6, 18, 8], l=[0, 0, -8], fov=50))
plano(10, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-123 · C03 recuo (V03) · Dashrath velho sozinho no corredor · E01',
      acoes=[velho(x=0, z=-6, look=1)], cam=dict(p=[.2, 1.6, -3.4, .4, 3.0, -.5], l=[0, 1.2, -6], fov=52))
plano(11, env='montanha', luz='dia', fx=['martelo'], abre=.3, cena='CEN-122 paredão · C25 close · o martelo bate na talhadeira (V08), faíscas',
      cam=dict(p=[1.0, 1.45, F(.3) + 1.8, .9, 1.4, F(.3) + 1.55], l=[.15, 1.2, F(.3) + .2], fov=44))
plano(14, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 vilarejo · C05 travelling (V17) · casas de barro, poeira dourada, a montanha atrás', trans='flash',
      cam=dict(p=[-6, 1.8, 16, -2, 1.8, 16], l=[-3, 3, 0, 1, 3, 0], fov=54))
plano(17, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C07 · Dashrath e Falguni na frente de casa · E03',
      acoes=[dash(x=-2.2, z=8.6, exp='feliz'), H('falg', x=-1.2, z=8.8, exp='feliz', look=-1)], cam=dict(p=[-1.2, 1.5, 12, -1.4, 1.45, 11.4], l=[-1.7, 1.2, 8.7], fov=50))
plano(23, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C03 recuo e grua (V03) · do vilarejo até a montanha enorme',
      cam=dict(p=[0, 1.6, 13, 0, 9, 24], l=[0, 2, 6, 0, 5, -8], fov=54))
plano(34, env='montanha', luz='dia', fx=['trilha'], cena='CEN-122 trilha · C05 travelling · Falguni atravessa pela encosta de pedras · E01',
      acoes=[H('falg', x=-6.6, y=0, z=-.6, exp='neutro', walk=True, vx=.9)], cam=dict(p=[-7.5, 1.4, 2.0, -5.5, 1.4, 2.0], l=[-6.5, 1.0, -1.2, -4.6, 1.0, -1.2], fov=52))
plano(39, env='montanha', luz='dia', fx=['trilha'], cena='CEN-122 · C21 holandesa · ela cai nas pedras · E05', tremor=[.3, .4],
      acoes=[H('falg', x=-4.6, y=-.25, z=-.6, exp='choque', pose='encolhido'), dict(p='falg', exp='nervoso', kw=40)], cam=dict(p=[-3.0, 1.3, 2.0, -3.2, 1.25, 1.6], l=[-4.6, 1.0, -.6], fov=52, roll=[0, -9]))
plano(43, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 → CEN-123 · C21 grua subindo (V04) · o hospital na cidade, do outro lado da montanha',
      cam=dict(p=[0, 4, 12, 0, 22, 8], l=[0, 3, -4, 0, 2, -32], fov=52))
plano(49, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C02 push-in · longe demais: a montanha gigante e o vilarejo pequeno',
      cam=dict(p=[10, 3, 22, 9, 3, 19], l=[0, 4, -6], fov=50))
plano(51, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C02 push-in lento · Dashrath sozinho, triste · E05',
      acoes=[dash(x=-2.0, z=8.6, exp='preocupado')], cam=dict(p=[-1.4, 1.6, 11.6, -1.6, 1.6, 11.0], l=[-2.0, 1.4, 8.6], fov=50))
plano(54, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C25 close · ele promete, olhos firmes · E15',
      acoes=[dash(x=-2.0, z=8.6, exp='determinado')], cam=dict(p=[-1.6, 1.8, 10.6, -1.65, 1.78, 10.3], l=[-2.0, 1.7, 8.6], fov=44))
plano(57, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C24 por cima do ombro · ele encara a montanha',
      acoes=[dash(x=.2, z=3.4, exp='determinado', look=-1)], cam=dict(p=[.7, 1.9, 5.2, .6, 1.85, 4.9], l=[0, 4, -6], fov=54))
plano(63, env='montanha', luz='dia', fx=['ferramentas'], abre=0, cena='CEN-122 · C25 close · o martelo e a talhadeira (V11)',
      cam=dict(p=[1.0, .8, F(0) + 2.6, .9, .75, F(0) + 2.4], l=[.3, .3, F(0) + 1.2], fov=44))
plano(68, env='montanha', luz='dia', fx=['martelo'], abre=0, sf=1, cena='CEN-122 · C11 · a primeira martelada na rocha (V08 → V09) · E15',
      acoes=[dash(**bate(0), exp='determinado')], cam=dict(p=[1.4, 1.4, F(0) + 2.6, 1.1, 1.35, F(0) + 2.2], l=[-.45, 1.3, F(0) + .6], fov=52))
plano(74, env='montanha', luz='dia', fx=['limpa'], cena='CEN-121 · C05 travelling · os vizinhos riem e chamam ele de louco · E02 (M11)',
      acoes=[dict(a, pose='apontando', look=-1) for a in viz(exp='deboche')], cam=dict(p=[-2.6, 1.5, 8.0, .6, 1.5, 8.0], l=[-2.2, 1.2, 5.2, .5, 1.2, 5.2], fov=50))
plano(81, env='montanha', luz='dia', fx=['martelo'], abre=.15, sf=1, cena='CEN-122 · C07 · ele continua, todo dia; o buraco cresce · E15',
      acoes=[dash(**bate(.15), exp='determinado')], cam=dict(p=[-1.0, 1.5, F(.15) + 3.4, -.9, 1.45, F(.15) + 3.0], l=[-.45, 1.3, F(.15) + .6], fov=52))
plano(85, env='montanha', luz='dia', fx=['sol'], abre=.35, sf=1, cena='CEN-122 · C05 · com sol forte (V10)',
      acoes=[dash(**bate(.35), exp='esforco')], cam=dict(p=[.9, 1.6, F(.35) + 2.6, .7, 1.6, F(.35) + 2.6], l=[-.45, 1.3, F(.35) + .6], fov=52))
plano(87, env='montanha', luz='dia', fx=['chuva'], abre=.55, sf=1, cena='CEN-122 · C05 · com chuva (V10) · FX chuva',
      acoes=[dash(**bate(.55), exp='determinado')], cam=dict(p=[-.8, 1.5, F(.55) + 2.6, -.6, 1.5, F(.55) + 2.6], l=[-.45, 1.3, F(.55) + .6], fov=52))
plano(89, env='montanha', luz='noite', fx=['noite'], abre=.8, sf=1, cena='CEN-122 · C07 · por 22 anos: noite, a barba fica branca (V10)',
      acoes=[velho(**bate(.8), exp='determinado')], cam=dict(p=[.9, 1.5, F(.8) + 2.8, .8, 1.45, F(.8) + 2.5], l=[-.45, 1.3, F(.8) + .6], fov=52))
plano(92, env='montanha', luz='dia', fx=['ultima'], abre=.96, ult=1, sf=1, caiT=rel(99, 92), cena='CEN-122 · C02 push-in · a última pedra cai (V08), poeira e luz atravessando', tremor=[2.4, .6],
      acoes=[velho(**bate(.96), exp='esforco'), dict(p='dashV', exp='choque', pose='parado', kw=99)], cam=dict(p=[1.2, 1.5, F(.96) + 3.4, .8, 1.4, F(.96) + 2.6], l=[-.1, 1.2, F(.96) - .5], fov=52))
plano(100, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-123 · C24 por cima do ombro · a cidade aparece no fim do corredor · E13',
      acoes=[velho(x=.3, z=-12.5, exp='alivio', look=-1)], cam=dict(p=[.8, 1.9, -10.8, .7, 1.85, -11.2], l=[-.3, 1.4, -30], fov=54))
plano(107, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-123 · C20 drone (V05) · 110 metros abertos na mão',
      cam=dict(p=[-4, 22, 10, 4, 22, -2], l=[0, 0, -6, 0, 0, -10], fov=50))
plano(115, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-123 · C17 primeiro plano desfocado · os vizinhos passam pelo caminho (M02)',
      acoes=[H('viz1', x=-.3, z=-3.0, exp='feliz', walk=True, vz=-1.0), H('viz2', x=.4, z=-4.4, exp='feliz', walk=True, vz=-1.0), H('falg', x=-.2, z=-6.0, s=.8, exp='feliz', walk=True, vz=-1.0)],
      cam=dict(p=[.9, 1.0, -.6, .8, 1.0, -1.4], l=[0, 1.0, -6], fov=50, foco=4))
plano(126, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-121 · C19 grua em arco · os vizinhos aplaudem · E03',
      acoes=[velho(x=0, z=3.0, exp='feliz')] + [dict(a, pose='comemora', exp='feliz', look=0) for a in viz()], cam=dict(p=[0, 2.0, 9.5, 0, 2.0, 9.5], l=[-.6, 1.2, 4.2], arc=[-20, 15], fov=54))
plano(132, env='montanha', luz='dia', fx=['aberto'], abre=1, cena='CEN-121 · C07 · "o Homem da Montanha": ele sorri tímido · E03',
      acoes=[velho(x=0, z=3.0, exp='feliz', pose='acenando')], cam=dict(p=[.4, 1.7, 5.2, .35, 1.65, 4.8], l=[0, 1.45, 3.0], fov=48))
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
