#!/usr/bin/env python3
"""Roteiro de 'O cachorro que salvou uma cidade' (roteiros/46-togo-corrida-do-soro.md): planos sobre as palavras da narração."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 53.39
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {11: 'dela.', 12: 'Alasca,', 33: 'inverno.', 40: 'zero.', 58: 'cachorros.', 110: 'Balto,', 113: '', 121: 'Togo…'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04', 'C08': 'V02'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

H = lambda p, **k: dict(dict(p=p, vis=True), **k)
def rel(w, w0): return round(WD[w]['s'] - WD[w0]['s'], 3)
DS = .5   # escala dos cães
def time(x0, z=0, vx=0, lead='togo', mus='sep', meio=('c2', 'c1'), exp='determinado', look=1):
    """o time do trenó: condutor em pé no trenó e três cães em fila, todos de 4 patas, de lado"""
    w = bool(vx); k = look
    out = [H(mus, x=x0, y=.25, z=z, exp=exp, look=k, pose='segurando', walk=False, **({'vx': vx} if vx else {}))]
    for i, d in enumerate(list(meio) + [lead]):
        out.append(H(d, x=x0 + k * (1.35 + i * .62), y=0, z=z, s=DS, exp='determinado', look=k, walk=w, **({'vx': vx} if vx else {})))
    return out
def ped(**k): return H('estatua', **dict(dict(x=0, y=1.1, z=-3, s=1.0, look=1), **k))
def togo(**k): return H('togo', **dict(dict(x=1.35, y=0, z=-2.3, s=.42, look=-1, exp='determinado'), **k))
def dra(**k): return H('dra', **dict(dict(x=-4.5, y=0, z=-3.1, exp='preocupado', look=1), **k))
TP = 'dia'; TN = 'noite'
plano(0, env='praca', luz=TP, fx=['limpa'], cena='CEN-130 · C19 grua em arco (V03) · a estátua de bronze do cachorro famoso; a câmera gira até um cão pequeno ao lado',
      acoes=[ped(), togo()], cam=dict(p=[-.6, 1.6, 1.6, -.6, 1.6, 1.6], l=[.4, 1.3, -3], arc=[-28, 22], fov=52))
plano(6, env='praca', luz=TP, fx=['limpa'], cena='CEN-130 · C25 close (V07) · Togo olha pra cima, para a estátua · E15',
      acoes=[ped(), togo()], cam=dict(p=[2.3, .55, -1.0, 2.2, .55, -1.3], l=[1.35, .45, -2.3], fov=44))
plano(12, env='cidadeN', luz=TN, fx=['limpa'], cena='CEN-150 · C20 drone (V05) · Alasca, 1925: a cidadezinha na nevasca, janelas acesas, fumaça nas chaminés', cam=dict(p=[2, 5, 6, 1, 6.5, 3.5], l=[0, 1, -8], fov=54))
plano(14, env='cidadeN', luz=TN, fx=['limpa'], cena='CEN-150 · C02 push-in (V02) · a doutora preocupada na frente das casas · E05',
      acoes=[dra()], cam=dict(p=[-3.9, 1.6, -.4, -4.1, 1.55, -1.3], l=[-4.5, 1.35, -3.1], fov=50))
plano(22, env='trilhaD', luz=TP, fx=['limpa'], cena='CEN-151 · C03 recuo subindo (V03) · a trilha de neve sem fim: o remédio estava a mais de mil quilômetros', cam=dict(p=[0, 1.5, 3, 0, 6, 9], l=[0, .5, -30], fov=52))
plano(31, env='trilhaN', luz=TN, fx=['limpa'], cena='CEN-151 · C16 câmera baixa (V02) · pleno inverno: Seppala encolhido, Togo deitado na neve · E14',
      acoes=[H('sep', x=0, z=0, exp='nervoso', pose='encolhido', look=1), H('togo', x=1.2, z=.1, s=DS, deita=True, look=-1)], cam=dict(p=[1.0, .5, 2.9, .9, .55, 2.5], l=[.6, .8, 0], fov=56))
plano(34, env='trilhaD', luz=TP, fx=['limpa'], cena='CEN-151 · C17 primeiro plano desfocado (V02) · neve caindo entre os pinheiros', cam=dict(p=[0, .5, 2, .3, .6, 1.4], l=[0, 1.6, -6], fov=60))
plano(35, env='gelo', luz=TP, fx=['semRacha'], tremor=[.1, .8], cena='CEN-151 · C07 (V07) · vento forte levantando neve, Seppala se encolhe · E05',
      acoes=[H('sep', x=0, z=0, exp='preocupado', pose='encolhido', look=1)], cam=dict(p=[1.4, 1.4, 2.4, 1.2, 1.4, 2.1], l=[0, 1.15, 0], fov=50))
plano(36, env='gelo', luz=TP, fx=['semRacha'], cena='CEN-151 · C25 close (V04) · cinquenta graus abaixo de zero · E14',
      acoes=[H('sep', x=0, z=0, exp='nervoso', pose='encolhido', look=1)], cam=dict(p=[.3, 1.6, .95, .27, 1.58, .75], l=[0, 1.52, 0], fov=42))
plano(41, env='cidadeN', luz=TN, fx=['limpa'], cena='CEN-150 · C07 (V05) · o avião antigo parado, coberto de gelo', cam=dict(p=[3.0, 1.9, 3.2, 3.6, 1.8, 2.4], l=[7.5, 1, -3], fov=50))
plano(45, env='cidadeN', luz=TN, fx=['limpa'], cena='CEN-150 · C25 close · a doutora tem uma ideia maluca · E20',
      acoes=[dra(exp='malicia', pose='apontando')], cam=dict(p=[-4.1, 1.7, -1.6, -4.15, 1.68, -1.85], l=[-4.5, 1.5, -3.1], fov=46))
plano(50, env='trilhaD', luz=TP, fx=['treno'], cena='CEN-151 · C07 (V07) · o trenó com a caixa do remédio e o time pronto · E15',
      acoes=time(-1.0), cam=dict(p=[.3, 1.2, 3.6, .15, 1.15, 3.1], l=[.2, .6, 0], fov=52))
plano(55, env='trilhaD', luz=TP, fx=['passa'], cena='CEN-151 · C05 travelling (V17) · revezamento: a caixa passa de um trenó para o outro (V05)', pa=.3,
      acoes=time(-2.6, meio=('c2',), lead='c1') + time(-2.2, z=-1.3, mus='mush2', meio=(), lead='c3'), cam=dict(p=[-1.6, 1.7, 3.4, -1.2, 1.7, 3.3], l=[-1.6, .5, -.6, -1.2, .5, -.6], fov=52))
plano(59, env='trilhaD', luz=TP, fx=['treno'], cena='CEN-151 · C20 drone (V05) · vinte trenós, dia e noite: o time corre pela trilha (M03, V06)',
      acoes=time(-3, vx=1.4), cam=dict(p=[-3, 5.5, 5, -.5, 6, 4.5], l=[-1.5, 0, -1, 1, 0, -1], fov=50))
plano(61, env='trilhaD', luz=TP, fx=['treno'], cena='CEN-151 · C16 câmera baixa, travelling (V17) · mais de cento e cinquenta cães: as patas correndo',
      acoes=time(-2, vx=1.5), cam=dict(p=[-.2, .3, 1.7, 2.4, .3, 1.7], l=[.4, .3, 0, 3.0, .3, 0], fov=54))
plano(65, env='trilhaD', luz=TP, fx=['treno'], cena='CEN-151 · C05 travelling (V17) · de dia', acoes=time(-2.5, vx=1.6), cam=dict(p=[-1.5, 1.4, 4.6, .8, 1.4, 4.6], l=[-1.0, .6, 0, 1.3, .6, 0], fov=50))
plano(67, env='trilhaN', luz=TN, fx=['treno'], cena='CEN-151 · C16 câmera baixa (V02) · de noite, sob a aurora', acoes=time(-2.5, vx=1.6), cam=dict(p=[-.6, .4, 3.8, .4, .45, 3.6], l=[-.2, 2.6, -8, .6, 2.8, -8], fov=58))
plano(68, env='gelo', luz=TP, fx=['semRacha'], cena='CEN-151 · C20 drone (V05) · o trecho mais longo e perigoso: o mar congelado sem fim, céu escuro', acoes=time(-3, vx=1.2), cam=dict(p=[-6, 7, 9, -3, 8, 7], l=[-1, 0, -2, 0, 0, -3], fov=52))
plano(76, env='gelo', luz=TP, fx=['semRacha'], cena='CEN-151 · C02 push-in (V02) · o cão da frente é pequeno: o Togo', acoes=time(-2.2, vx=.6), cam=dict(p=[2.4, 1.0, 3.0, 2.2, .8, 2.0], l=[1.6, .45, 0, 2.0, .4, 0], fov=50))
plano(81, env='gelo', luz=TP, fx=['semRacha'], cena='CEN-151 · C25 close (V07) · Togo puxando, focinho no vento · E15', acoes=time(-1.8, vx=.5), cam=dict(p=[1.75, .55, 1.3, 1.95, .55, 1.25], l=[1.35, .45, 0, 1.6, .45, 0], fov=44))
plano(83, env='gelo', luz=TP, fx=['semRacha'], cena='CEN-151 · C05 travelling (V17) · atravessando o mar congelado (M03, V06)', acoes=time(-3, vx=1.6), cam=dict(p=[-2.0, 1.3, 4.4, 1.4, 1.3, 4.4], l=[-1.2, .6, 0, 2.2, .6, 0], fov=52))
plano(88, env='gelo', luz=TP, fx=['racha'], tremor=[.25, 1.6], r0=.15, cena='CEN-151 · C16 câmera baixa (V04) · o gelo rachando embaixo das patas (FX42)', acoes=time(-3.5, vx=1.6), cam=dict(p=[1.0, .35, 2.4, 1.6, .35, 2.4], l=[0, .2, -.4, 1.4, .3, -.4], fov=56))
plano(95, env='cidadeA', luz='alvorada', fx=['limpa'], trans='flash', cena='CEN-150 · C20 drone (V05) · cinco dias e meio depois: amanhecer na cidadezinha', cam=dict(p=[-2, 5, 6, -1, 4, 4], l=[0, 1, -8], fov=54))
plano(100, env='cidadeA', luz='alvorada', fx=['limpa'], cena='CEN-150 · C07 (V07) · o remédio chegou: a doutora abraça a caixa · E13',
      acoes=[dra(exp='alivio', pose='segurando', prop='caixote'), H('mush2', x=-3.3, z=-3.0, exp='feliz', look=-1)], cam=dict(p=[-3.9, 1.6, -.5, -3.95, 1.58, -.9], l=[-3.9, 1.3, -3.1], fov=50))
plano(103, env='trilhaD', luz=TP, fx=['treno'], cena='CEN-151 · C05 travelling (V17) · quem puxou o último trecho foi o Balto (M03, V06)', mus='mush2', lead='balto',
      acoes=time(-2.5, vx=1.4, mus='mush2', meio=('c3', 'c2'), lead='balto'), cam=dict(p=[-.6, 1.2, 4.2, 2.2, 1.2, 4.2], l=[-.2, .6, 0, 2.6, .6, 0], fov=52))
plano(111, env='praca', luz=TP, fx=['limpa'], trans='flash', cena='CEN-130 · C02 push-in (V02) · ele virou estátua e ficou famoso', acoes=[ped(), togo()], cam=dict(p=[0, 1.5, 1.8, 0, 1.6, .6], l=[0, 1.5, -3], fov=50))
plano(118, env='praca', luz=TP, fx=['limpa'], cena='CEN-130 · C24 por cima do ombro (V07) · mas sem o Togo… ele olha a estátua', acoes=[ped(), togo()], cam=dict(p=[2.9, .75, -1.2, 2.8, .8, -1.4], l=[.4, .9, -2.9], fov=54))
plano(122, env='praca', luz=TP, fx=['limpa'], cena='CEN-130 · C03 recuo (V03) · o remédio nem teria chegado lá: o pequeno ao lado da estátua', acoes=[ped(), togo(exp='feliz')], cam=dict(p=[.8, 1.0, -.2, 1.4, 2.6, 3.4], l=[.6, .8, -2.7], fov=50))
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
