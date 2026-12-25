#!/usr/bin/env python3
"""Roteiro de 'A caixa-preta é laranja' (roteiros/44-caixa-preta-laranja.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 43.73
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {1: 'caixa-preta', 2: '', 4: 'avião…', 7: 'preta.', 10: 'laranja.', 16: 'só.', 18: 'duas:', 50: 'indestrutíveis.', 92: 'simples:', 105: 'E', 110: 'caixa-preta?', 111: '', 112: 'Isso…'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
L = 'interiorDia'
def lia(**k): return H('lia', **dict(dict(x=-1.1, z=-.2, exp='determinado', look=1), **k))
def rafa(**k): return H('rafa', **dict(dict(x=1.15, z=-.2, exp='neutro', look=-1), **k))
G1 = dict(p=[.7, 1.4, .9, .6, 1.35, .6], l=[0, 1.05, -.6], fov=44)
plano(0, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C25 close de lente aberta (V04) · o gravador laranja girando no pedestal', cam=G1)
plano(5, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C17 (V07) · de outro ângulo: não é preta', cam=dict(p=[-.9, 1.15, .7, -.8, 1.15, .5], l=[0, 1.05, -.6], fov=42))
plano(8, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C07 · ela é laranja; Rafa admira · E03',
      acoes=[rafa(x=.8, z=.3, exp='feliz')], cam=dict(p=[.5, 1.5, 2.6, .45, 1.48, 2.3], l=[.4, 1.15, -.3], fov=50))
plano(11, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C02 push-in (V04) · e nem é uma caixa só', cam=dict(p=[0, 1.6, 1.6, 0, 1.4, .8], l=[0, 1.05, -.6], fov=46))
plano(17, env='lab', luz=L, fx=['duas'], cena='CEN-147 · C07 · são duas: a segunda aparece (V11)', cam=dict(p=[.3, 1.4, .9, .28, 1.38, .7], l=[.25, 1.05, -.55], fov=44))
plano(19, env='raioX', luz=L, fx=['ondas'], cena='CEN-146 · C02 push-in · anéis de som saem da cabine e correm até a cauda', cam=dict(p=[6, 3, 14, 5, 2.5, 11], l=[0, 0, 0], fov=50))
plano(26, env='raioX', luz=L, fx=['dados'], cena='CEN-146 · C05 travelling (V17) · pulsos de dados saem das asas para a cauda', cam=dict(p=[2, 9, 12, -2, 9, 12], l=[0, 0, 0, -3, 0, 0], fov=52))
plano(34, env='raioX', luz=L, fx=['transp'], cena='CEN-146 · C05 travelling (V17) · o avião fica transparente; a câmera corre até a cauda', cam=dict(p=[4, 1.5, 9, -4, 1.2, 6], l=[2, 0, 0, -7, 0, 0], fov=48))
plano(40, env='raioX', luz=L, fx=['cauda'], cena='CEN-146 · C25 close (V04) · os dois gravadores na cauda', cam=dict(p=[-6.0, .9, 2.6, -6.4, .7, 2.0], l=[-7.4, -.1, 0], fov=44, foco=2.4))
plano(47, env='lab', luz=L, fx=['limpa'], cena='CEN-147 · C11 (V04) · Lia, confiante: quase indestrutíveis · E15',
      acoes=[lia(x=-.6, z=.5, exp='determinado', pose='cintura'), rafa(x=.65, z=.5)], cam=dict(p=[0, 1.45, 2.9, 0, 1.45, 2.6], l=[0, 1.2, -.2], fov=54))
plano(51, env='lab', luz=L, fx=['canhao'], cena='CEN-147 · C16 lente aberta (V02) · o canhão dispara o gravador contra a placa (V08 → V09)', tiro=.5,
      cam=dict(p=[-.9, 1.3, -1.0, -.7, 1.3, -1.1], l=[2.8, 1.0, -2.2], fov=60))
plano(55, env='lab', luz=L, fx=['canhao'], tremor=[.08, .4], cena='CEN-147 · C25 close (replay) · o impacto na placa, poeira', tiro=.35,
      cam=dict(p=[.5, 1.2, -.2, .55, 1.18, -.4], l=[2.4, .95, -2.2], fov=58))
plano(63, env='lab', luz=L, fx=['fogo'], cena='CEN-147 · C02 push-in · o gravador dentro do forno em chamas', cam=dict(p=[.9, 1.05, -1.4, .9, .95, -2.1], l=[.9, .7, -4.0], fov=50))
plano(70, env='lab', luz=L, fx=['fogo'], cena='CEN-147 · C07 · Rafa recua do calor · E04',
      acoes=[rafa(x=1.6, z=-2.6, exp='choque', look=-1)], cam=dict(p=[-.3, 1.4, -.6, -.35, 1.4, -.8], l=[1.2, 1.1, -3.2], fov=52))
plano(73, env='fundo', luz='dia', fx=['cai'], cena='CEN-141 · C04 descendo (V05) · o gravador afunda e pousa na areia (V08)', cam=dict(p=[1.2, 3.5, 2.0, 1.0, 1.2, 1.4], l=[0, 3.0, -2, 0, .3, -2], fov=50))
plano(77, env='fundo', luz='dia', fx=['apito'], cena='CEN-141 · C02 push-in · ondas de sinal saem do sinalizador', cam=dict(p=[1.4, 1.0, 1.6, 1.1, .9, 1.0], l=[.1, .3, -2], fov=48))
plano(82, env='fundo', luz='dia', fx=['apito'], cena='CEN-141 · C20 drone (V05) · por pelo menos 30 dias, o sinal continua', cam=dict(p=[2, 3.5, 4, 3, 5.5, 5], l=[0, .2, -2], fov=52))
plano(87, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C07 · Lia, desconfiada: e a cor? · E18',
      acoes=[lia(exp='desconfiado')], cam=dict(p=[-.6, 1.45, 1.4, -.65, 1.45, 1.15], l=[-1.0, 1.3, -.2], fov=48))
plano(91, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C11 · é simples · E03',
      acoes=[lia(exp='feliz', pose='apontando')], cam=dict(p=[-.3, 1.4, 1.8, -.4, 1.4, 1.5], l=[-.6, 1.2, -.4], fov=50))
plano(93, env='destrocos', luz='alvorada', fx=['lanterna'], cena='CEN-155 · C24 por cima do ombro (V07) · Lia procura com a lanterna nos destroços cinzas', acha=.8,
      acoes=[lia(x=-.8, z=.2, exp='determinado', look=1)], cam=dict(p=[-1.6, 1.7, 1.6, -1.5, 1.65, 1.3], l=[.6, .6, -3, 1.2, .4, -3.2], fov=50))
plano(97, env='destrocos', luz='alvorada', fx=['achou'], cena='CEN-155 · C25 close (V04) · o laranja forte brilha no meio do cinza', cam=dict(p=[2.5, .9, -2.3, 2.4, .8, -2.5], l=[1.6, .25, -3.2], fov=46))
plano(101, env='destrocos', luz='alvorada', fx=['achou'], cena='CEN-155 · C03 recuo (V03) · lá de longe, só o laranja aparece', cam=dict(p=[1.0, 2.5, 1.5, .5, 6, 7], l=[1.6, 0, -3.2], fov=50))
plano(105, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C07 · Rafa coça a cabeça: por que preta? · E18',
      acoes=[rafa(exp='desconfiado')], cam=dict(p=[.6, 1.45, 1.4, .65, 1.45, 1.15], l=[1.1, 1.3, -.2], fov=48))
plano(112, env='lab', luz=L, fx=['gira'], cena='CEN-147 · C03 recuo (V03) · os dois dão de ombros e riem · E18 → E03',
      acoes=[lia(x=-.6, z=.5, exp='desconfiado', pose='cintura'), rafa(x=.65, z=.5, exp='desconfiado', pose='cintura'), dict(p='lia', exp='feliz', kw=114), dict(p='rafa', exp='feliz', kw=114)],
      cam=dict(p=[0, 1.4, 2.2, 0, 1.8, 3.4], l=[0, 1.15, -.3], fov=54))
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
