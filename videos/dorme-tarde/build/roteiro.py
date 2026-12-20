#!/usr/bin/env python3
"""Roteiro de 'Dormir tarde cobra 6 preços' (roteiros/11-quem-dorme-tarde.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 44.83
# grafia do roteiro (o reconhecimento errou palavras)
TXT = {20: 'pra', 28: 'Um:', 29: 'Pavio', 30: '', 31: 'curto.', 38: 'Dois:', 47: 'Três:', 57: 'Quatro:', 66: 'Cinco:', 69: 'dá', 71: 'Seis:', 73: 'Passa', 90: 'teste:'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04',
        'C03': 'V03', 'C16': 'V02', 'C17': 'V07', 'C18': 'V07', 'C19': 'V03', 'C20': 'V05', 'C21': 'V04', 'C22': 'V02', 'C23': 'V02', 'C24': 'V07', 'C25': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

C = lambda **k: dict(dict(p='caio', vis=True), **k)
CAMA = dict(x=0, z=-1.75, y=-.42)          # sentado na cama (o edredom cobre as pernas)
DEITADO = dict(x=0, z=-2.35, y=-.66)       # deitado: só a cabeça acima do edredom
# ---------------- Bloco 1: gancho (quarto à noite, CEN-75) ----------------
plano(0, env='quarto', luz='noite', fx=['brilhoCel'], hora='03:00', pisca=True, tit='6 PREÇOS DE DORMIR TARDE', cena='CEN-75 noite · C16 lente aberta · E09 · FX relógio',
      acoes=[C(**CAMA, exp='tedio', pose='celular')],
      cam=dict(p=[-1.1, .95, -1.75, -.9, 1.1, -.9], l=[-1.72, .86, -2.3, -.6, 1.1, -1.9], fov=60, foco=[.6, 1.4], ab=1.6))
plano(4, env='quarto', luz='noite', fx=['brilhoCel'], hora='03:00', lista=0, cena='CEN-75 noite · C07 · E09 · M01 · lista (V11)',
      acoes=[C(**CAMA, exp='tedio', pose='celular')],
      cam=dict(p=[.3, 1.45, .9, .2, 1.4, .4], l=[0, 1.15, -1.75]))
plano(7, env='quarto', luz='noite', fx=['brilhoCel'], hora='03:00', lista=0, cena='CEN-75 noite · C25 close lente aberta · E04 (kw "último")',
      acoes=[C(**CAMA, exp='tedio', pose='celular'), dict(p='caio', exp='choque', kw=9)],
      cam=dict(p=[.08, 1.32, -.75, .06, 1.3, -.95], l=[0, 1.25, -1.75], fov=62))
# ---------------- mergulho na tela (C08) ----------------
plano(17, env='tela', luz='noite', fx=['tela1'], trans='flash', cena='C08 mergulho · CEN-95 tela · C01 · FX conversa',
      cam=dict(p=[.25, 1.6, 4.2, .1, 1.55, 3.0], l=[0, 1.5, 0], fov=40, foco=3.2, ab=1.4))
plano(23, env='tela', luz='noite', fx=['tela2'], cena='CEN-95 · C07 · FX vídeo chega (V11)',
      cam=dict(p=[-.15, 1.4, 2.7, -.1, 1.4, 2.3], l=[0, 1.45, 0], fov=40, foco=2.5, ab=1.4))
# ---------------- 1: pavio curto (cozinha, CEN-76) ----------------
plano(28, env='cozinha', luz='interiorDia', fx=['limpa'], lista=1, nova=True, novaT=.5, cena='CEN-76 · C07 · E06 · M09 caneca · lista (V11)',
      acoes=[C(x=-.3, z=-1.7, exp='bravo', pose='segurando', prop='caneca')],
      cam=dict(p=[.2, 1.55, 1.6, .1, 1.5, 1.1], l=[-.3, 1.4, -1.7]))
plano(32, env='cozinha', luz='interiorDia', fx=['cafe'], lista=1, tremor=[.5, .25], cena='CEN-76 · C21 holandesa · E06 → E12 · FX respingo de café (V08)',
      acoes=[C(x=-.3, z=-1.7, exp='bravo', pose='segurando', prop='caneca'), dict(p='caio', exp='furia', kw=35)],
      cam=dict(p=[-.9, 1.4, .9, -.6, 1.45, .6], l=[-.3, 1.35, -1.7], roll=[0, 9], fov=50))
# ---------------- 2: explosão ----------------
plano(38, env='cozinha', luz='interiorDia', fx=['fumaca'], lista=2, nova=True, novaT=.9, cena='CEN-76 · C17 primeiro plano (torradeira) · FX fumaça (V06) · lista',
      acoes=[C(x=-.5, z=-1.4, exp='preocupado', look=1)],
      cam=dict(p=[1.05, 1.25, -1.2, .85, 1.3, -1.0], l=[-.2, 1.25, -1.6], fov=50, foco=[.5, 1.6], ab=1.6))
plano(40, env='cozinha', luz='interiorDia', fx=['raiva'], lista=2, tremor=[1.55, .35], cena='CEN-76 · C11 · E12 fúria, rosto vermelho · FX fumaça na cabeça · tremor V08',
      acoes=[C(x=-.3, z=-1.6, exp='furia', cab='#E8553E', pose='punho')],
      cam=dict(p=[0, 1.5, .7, -.05, 1.5, .1], l=[-.3, 1.45, -1.6], fov=52))
# ---------------- 3: memória (corredor, CEN-96) ----------------
plano(47, env='corredor', luz='interiorDia', fx=['duvida'], lista=3, nova=True, novaT=.9, cena='CEN-96 · C05 travelling · E16 · FX "?" (V11) · lista',
      acoes=[C(x=.2, z=-1.9, exp='espanto')],
      cam=dict(p=[-.6, 1.4, 1.5, .5, 1.4, 1.5], l=[-.3, 1.3, -2.0, .4, 1.3, -2.0], fov=50))
plano(50, env='corredor', luz='interiorDia', fx=['duvida'], lista=3, cena='CEN-96 · C07 close · E05',
      acoes=[C(x=.2, z=-1.9, exp='preocupado', look=-1)],
      cam=dict(p=[.3, 1.7, -.2, .25, 1.68, -.55], l=[.2, 1.6, -1.9]))
plano(53, env='corredor', luz='interiorDia', fx=['chaves'], lista=3, cena='CEN-96 · C16 lente aberta · FX brilho nas chaves (V11)',
      acoes=[C(x=.2, z=-1.9, exp='preocupado', look=-1)],
      cam=dict(p=[-.7, 1.25, -1.6, -.85, 1.2, -1.9], l=[-1.2, .97, -2.55], fov=58, foco=[.6, .75], ab=1.8))
# ---------------- 4: cabeça dispersa (escritório em casa, CEN-21) ----------------
plano(57, env='escritorio', luz='interior', fx=['notif'], lista=4, nova=True, novaT=.8, cena='CEN-21 casa · C18 troca de foco · E04 · FX notificações (V11) · lista',
      acoes=[C(x=0, z=-1.6, exp='choque')],
      cam=dict(p=[.2, 1.55, 1.2, .1, 1.6, .9], l=[0, 1.55, -1.6], fov=50, foco=[.9, 2.5], ab=1.6))
plano(60, env='escritorio', luz='interior', fx=['notif'], lista=4, cena='CEN-21 casa · C19 grua em arco · E04 · olhar V07 de notificação em notificação',
      acoes=[C(x=0, z=-1.6, exp='choque', look=-1), dict(p='caio', look=1, kw=62), dict(p='caio', look=-1, kw=64), dict(p='caio', look=1, kw=65)],
      cam=dict(p=[0, 1.75, 1.4, 0, 1.75, 1.4], l=[0, 1.6, -1.6], arc=[-14, 12], fov=52))
# ---------------- 5: desânimo (sala com chuva, CEN-74) ----------------
plano(66, env='salaChuva', luz='interior', fx=['chuva'], lista=5, nova=True, novaT=1.3, cena='CEN-74 chuva · C03 · E09 · lista',
      acoes=[C(x=-1.3, z=-2.7, y=-.38, exp='tedio')],
      cam=dict(p=[.6, 1.45, 1.8, .6, 1.45, 1.8], l=[-1.2, 1.1, -2.6], arc=[8, -6], fov=52))
plano(68, env='salaChuva', luz='interior', fx=['chuva'], lista=5, cena='CEN-74 chuva · C07 · E05 · afunda (V05)',
      acoes=[C(x=-1.3, z=-2.7, y=-.38, exp='preocupado'), dict(p='caio', y=-.5, kw=70)],
      cam=dict(p=[-.6, 1.35, -.6, -.7, 1.3, -.9], l=[-1.3, 1.15, -2.7]))
# ---------------- 6: exaustão (calçada, CEN-72) ----------------
plano(71, env='calcada', luz='dia', fx=['limpa'], lista=6, nova=True, novaT=1.0, bat=[6, 5], cena='CEN-72 · C05 · E09 · M02 lento (V06) · bateria · lista',
      acoes=[C(x=.3, z=-1.0, y=.12, exp='tedio', walk=True, vz=-.35)],
      cam=dict(p=[1.6, 1.4, .6, 1.4, 1.4, .1], l=[.3, 1.2, -1.2, .3, 1.2, -1.6], fov=50))
plano(73, env='calcada', luz='dia', fx=['limpa'], lista=6, bat=[5, 4], cena='CEN-72 · C07 · E09 · bateria',
      acoes=[C(x=.3, z=-1.6, y=.12, exp='tedio', walk=True, vz=-.3)],
      cam=dict(p=[.45, 1.6, .2, .4, 1.6, -.15], l=[.3, 1.5, -1.9]))
plano(77, env='quarto', luz='noite', fx=['brilhoCel'], hora='01:30', lista=6, bat=[4, 9], cena='CEN-75 noite · C20 drone · E09 · bateria quase não carrega',
      acoes=[C(**CAMA, exp='tedio', pose='celular')],
      cam=dict(p=[1.4, 2.9, 1.2, .7, 2.1, .4], l=[0, 1.0, -1.75, 0, 1.1, -1.75], fov=50))
# ---------------- o teste ----------------
plano(88, env='quarto', luz='noite', fx=['zzz'], hora='22:00', tit='FAZ O TESTE', lista=6, bat=[9, 35], cena='CEN-75 noite · C01 · E17 dormindo · FX Z (V06) · bateria',
      acoes=[C(**DEITADO, exp='sono')],
      cam=dict(p=[.3, 1.6, .6, .2, 1.45, .0], l=[0, .95, -2.35], fov=50))
plano(91, env='quarto', luz='noite', fx=['zzz', 'longe'], hora='22:00', lista=6, bat=[35, 70], cena='CEN-75 noite · C16 · celular carregando longe · E17 · bateria',
      acoes=[C(**DEITADO, exp='sono')],
      cam=dict(p=[-1.0, .95, -1.6, -.75, 1.05, -1.2], l=[-1.4, .85, -2.4, -.2, .95, -2.35], fov=58, foco=[.6, 1.3], ab=1.6))
plano(96, env='quartoDia', luz='interiorDia', fx=['limpa'], hora='07:00', lista=6, bat=[70, 100], cena='CEN-75 manhã · C22 vertigem · E03 · M espreguiçar (V04) · bateria (V11)',
      acoes=[C(**CAMA, exp='feliz', pose='comemora', olheira=False)],
      cam=dict(p=[.2, 1.4, 1.6, .15, 1.38, -.2], l=[0, 1.3, -1.75], fov=[30, 58]))
plano(100, env='quartoDia', luz='interiorDia', fx=['limpa'], hora='07:00', lista=6, todos=True, bat=[100, 100], cena='CEN-75 manhã · C25 · E02 · M09 apontar · lista inteira pulsa',
      acoes=[C(**CAMA, exp='deboche', pose='apontando', olheira=False)],
      cam=dict(p=[.1, 1.4, -.6, .08, 1.38, -.8], l=[0, 1.3, -1.75], fov=60))
plano(106, env='quartoDia', luz='interiorDia', fx=['limpa'], hora='07:00', lista=6, balao=True, cena='CEN-75 manhã · C07 · E03 · FX balão (V11)',
      acoes=[C(**CAMA, exp='feliz', pose='acenando', olheira=False)],
      cam=dict(p=[.2, 1.5, .3, .15, 1.5, .0], l=[0, 1.3, -1.75]))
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
