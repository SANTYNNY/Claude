#!/usr/bin/env python3
"""Roteiro de 'AgendeGo: a prateleira do Rafael' (roteiros/08-agendego-rafael.md) -> build/roteiro.json.
Tempos: início de cada plano = início da palavra-chave na narração (faster-whisper, build/palavras.json).
Códigos da biblioteca em cada plano: CEN (05), C (04-câmera), M (04-movimentos), E (03), FX.
Sem legenda na tela (pedido do usuário): o campo cap continua no json, mas o .cap fica escondido."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
WD = json.loads((AQUI / 'palavras.json').read_text())
FIM = 70.4
# grafia do roteiro (o reconhecimento separou a marca)
TXT = {97: 'AgendeGo,', 98: '', 171: 'AgendeGo', 172: '', 175: '7'}

def palavra(i):
    return TXT.get(i, WD[i]['w'].strip())

CAMV = {'C01': 'V02', 'C02': 'V04', 'C04': 'V05', 'C05': 'V17', 'C06': 'V07', 'C07': 'V07', 'C10': 'V02', 'C11': 'V04', 'C15': 'V04'}
P = []
def plano(w0, **k):
    k['w0'] = w0; P.append(k)

RF = dict(p='rafael', vis=True)
CL = dict(p='cliente', vis=True)
CA = dict(p='clienteA', vis=True, x=1.7, z=-2.15, y=.05, sent=True, exp='neutro')
CB_ = dict(p='clienteB', vis=True, x=1.7, z=-2.15, y=.05, sent=True, exp='tedio')
ESP = [dict(p='espera1', vis=True, x=-4.0, z=.15, y=-.13, sent=True), dict(p='espera2', vis=True, x=-4.0, z=.85, y=-.13, sent=True),
       dict(p='espera3', vis=True, x=-4.0, z=1.55, y=-.13, sent=True)]
CORTA = dict(RF, x=2.75, z=-2.25, pose='segurando', prop='tesoura', look=-1)
B = 'barbearia'
# ---------------- Bloco 1: gancho (0–4,8 s) ----------------
plano(0, env=B, luz='interiorDia', fx=['precos'], cena='CEN-62 · C04 · E01 · M09 (cortando) · FX15 etiquetas (V11)',
      acoes=[dict(CORTA, exp='feliz'), CA],
      cam=dict(p=[1.4, 4.0, 4.6, -.7, 2.2, 1.4], l=[-1.0, 1.2, -3.6, -1.9, 1.8, -3.6], c='pico'))
plano(10, env=B, luz='interiorDia', fx=['limpa'], cena='CEN-62 · C07 · E03 · M09 · olhar V07',
      acoes=[dict(CORTA, exp='feliz'), CA],
      cam=dict(p=[3.3, 1.78, .5, 3.15, 1.76, .1], l=[2.6, 1.55, -2.25], c='pico'))
# ---------------- Bloco 2: a prateleira cheia (4,8–12,8 s) ----------------
plano(13, env=B, luz='interiorDia', fx=['limpa'], cena='CEN-62 · C05 · E03 · M03 (apresenta, V10)',
      acoes=[dict(RF, x=-1.15, z=-2.5, exp='feliz', pose='cintura', look=-1), dict(p='rafael', kw=17, pose='apontando')],
      cam=dict(p=[.4, 1.9, 1.5, -.8, 1.9, 1.5], l=[-.8, 1.7, -3, -2.0, 1.7, -3], c='pico'))
plano(19, env=B, luz='interiorDia', fx=['itens'], ft=[19, 20, 23], cena='CEN-62 · C01 · FX realce por produto (V04)',
      cam=dict(p=[-2.9, 1.95, -.5, -2.9, 1.9, -1.3], l=[-2.9, 1.85, -3.7], c='pico'))
plano(24, env=B, luz='interiorDia', fx=['limpa'], cena='CEN-62 · C04 · E03 → E12 · M02 (traz a caixa, V05)',
      acoes=[dict(RF, x=-.1, z=-2.3, exp='feliz', pose='segurando', prop='caixa', walk=True, vx=-.55, look=-1), dict(p='rafael', kw=28, exp='deboche')],
      cam=dict(p=[1.3, 2.2, 2.6, .4, 1.9, 1.4], l=[-.6, 1.4, -2.4, -1.2, 1.5, -2.6], c='pico'))
# ---------------- Bloco 3: três meses depois, pegando pó (12,8–20,2 s) ----------------
plano(30, env=B, luz='interiorDia', fx=['p3m'], trans='fusao', cena='FUS · CEN-62 · C01 · FX15 placa (V11) · pó',
      cam=dict(p=[-2.9, 2.2, 1.0, -2.9, 2.2, .2], l=[-2.9, 2.1, -3], c='pico'))
plano(33, env=B, luz='interiorDia', fx=['po'], cena='CEN-62 · C01 · FX pó e teia · etiqueta cai (V08 → V09)',
      cam=dict(p=[-2.2, 1.75, -.5, -2.5, 1.65, -1.3], l=[-2.9, 1.6, -3.7], c='pico'))
plano(38, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C05 · E09/E01/E10 (coro na espera) · M09',
      acoes=[dict(ESP[0], exp='tedio'), dict(ESP[1], exp='neutro', look=1), dict(ESP[2], exp='sono')],
      cam=dict(p=[1.4, 1.65, .4, 1.3, 1.6, 1.3], l=[-4.0, 1.15, .6, -4.0, 1.15, 1.1], c='pico'))
plano(43, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C01 · E01 · M09 (cadeira ocupada)',
      acoes=[dict(CORTA, exp='feliz'), CA],
      cam=dict(p=[2.3, 1.65, 1.3, 2.2, 1.6, .3], l=[2.15, 1.35, -2.3], c='pico'))
# ---------------- Bloco 4: a correria (20,2–25,8 s) ----------------
plano(47, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C05 · E07 (suor) · M02 corre (V05)',
      acoes=[dict(RF, x=-2.2, z=-2.2, exp='nervoso', pose='segurando', prop='tesoura', walk=True, vx=1.5, look=1)],
      cam=dict(p=[-1.6, 1.8, 1.2, 1.2, 1.8, 1.2], l=[-1.8, 1.4, -2.4, 1.0, 1.4, -2.4], c='pico'))
plano(53, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C07 · E07 · M09 (corte rápido)',
      acoes=[dict(CORTA, exp='nervoso'), CA],
      cam=dict(p=[2.5, 1.7, .7, 2.4, 1.68, .3], l=[2.2, 1.45, -2.3], c='pico'))
plano(56, env=B, luz='interiorDia', fx=['poFica'], trans='chicote', cena='CHI · CEN-62 · C07 · E07 · outro cliente',
      acoes=[dict(CORTA, exp='nervoso'), CB_],
      cam=dict(p=[.9, 1.7, .6, 1.0, 1.66, .2], l=[2.1, 1.45, -2.3], c='pico'))
plano(60, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C04 · E03 · M03 (acena) · cliente sai (V05)',
      acoes=[dict(RF, x=-1.6, z=-2.5, exp='feliz', pose='acenando', look=1), dict(CL, x=-.5, z=-1.8, exp='feliz', pose='parado', walk=True, vx=1.3, look=1)],
      cam=dict(p=[-.7, 1.9, 2.4, -1.1, 1.85, 1.6], l=[-1.4, 1.5, -2.8], c='pico'))
# ---------------- Bloco 5: o comentário e a ficha (25,8–34,1 s) ----------------
plano(63, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C04 · E01 → E05 · M03 (aponta a prateleira)',
      acoes=[dict(CL, x=-1.35, z=-2.0, exp='neutro', pose='apontando', look=-1), dict(RF, x=.15, z=-2.5, exp='neutro', pose='segurando', prop='tesoura', look=-1),
             dict(p='cliente', kw=68, exp='preocupado', look=1)],
      cam=dict(p=[-.3, 1.9, 3.1, -.55, 1.8, 2.3], l=[-.6, 1.45, -2.6], c='pico'))
plano(71, env=B, luz='interiorDia', fx=['itens'], ft=[76], cena='CEN-62 · C07 · E05 · M03 → M10 (dá de ombros) · realce pomada',
      acoes=[dict(CL, x=-2.2, z=-2.3, exp='preocupado', pose='apontando', look=-1), dict(p='cliente', kw=77, pose='cintura', exp='tedio', look=1)],
      cam=dict(p=[-1.4, 1.76, -.3, -1.5, 1.74, -.65], l=[-2.3, 1.6, -2.4], c='pico'))
plano(79, env=B, luz='interiorDia', fx=['ficha'], ft=[84], cena='CEN-62 · C07 · E01 → E04 · FX ficha cai (V08 → V09) · tremor',
      acoes=[dict(RF, x=.2, z=-2.4, exp='neutro', pose='parado'), dict(p='rafael', kw=84, exp='choque', pose='encolhido')],
      cam=dict(p=[.5, 1.95, -.1, .45, 1.95, -.45], l=[.2, 1.98, -2.4], c='pico'))
# ---------------- Bloco 6: o cliente compra; falta a hora certa (34,1–38,5 s) ----------------
plano(85, env=B, luz='interiorDia', fx=['poFica'], cena='CEN-62 · C01 · E03 · M09 (pomada na mão)',
      acoes=[dict(CL, x=-1.2, z=-2.2, exp='feliz', pose='segurando', prop='pomada')],
      cam=dict(p=[-.7, 1.8, .8, -.75, 1.75, .1], l=[-.9, 1.55, -2.2], c='pico'))
plano(88, env=B, luz='interiorDia', fx=['relogio'], ft=[95], cena='CEN-62 · C01 · FX relógio corre e trava na hora certa (V08)',
      cam=dict(p=[-.5, 3.3, -2.0, -.52, 3.42, -2.85], l=[-.55, 3.5, -3.95], c='pico'))
# ---------------- Bloco 7: a agenda oferece (38,5–59,6 s) ----------------
plano(96, env=B, luz='interiorDia', fx=['foneLogo'], cena='CEN-62 · C01 · celular acende com o app (V11)',
      cam=dict(p=[.7, 1.95, -1.4, .15, 1.6, -2.65], l=[.1, 1.5, -3.47], c='pico'))
plano(105, env='sala', luz='interior', fx=['foneSala'], trans='fusao', cena='FUS · CEN-63 · C01 (mergulho na tela) · E01 · M09',
      acoes=[dict(CL, x=0, z=-2.3, y=-.1, sent=True, exp='feliz', pose='segurando', prop='nada')],
      cam=dict(p=[0, 1.55, 1.8, .06, 1.27, -1.25], l=[0, 1.25, -2.3, .06, 1.24, -1.75], c='pico'))
plano(113, env='sala', luz='interior', fx=['foneSala'], trans='flash', cena='FLASH · CEN-63 · C01 · tela Aproveite e adicione',
      acoes=[dict(CL, x=0, z=-2.3, y=-.1, sent=True, exp='feliz', pose='segurando', prop='nada')],
      cam=dict(p=[.12, 1.36, -.42, .06, 1.31, -.72], l=[.06, 1.25, -1.75], c='pico'))
plano(118, env='sala', luz='interior', fx=['bump'], ft=[119, 125, 127], cena='CEN-63 · C07 · toque em barba, pomada, perfume (V04) · total sobe',
      acoes=[dict(CL, x=0, z=-2.3, y=-.1, sent=True, exp='feliz', pose='segurando', prop='nada')],
      cam=dict(p=[-.05, 1.4, -.9, .02, 1.36, -1.0], l=[.06, 1.3, -1.75], c='pico'))
plano(128, env='sala', luz='interior', fx=['bumpTudo'], ft=[129], cena='CEN-63 · C01 · resumo com total · toque em Confirmar',
      acoes=[dict(CL, x=0, z=-2.3, y=-.1, sent=True, exp='feliz', pose='segurando', prop='nada')],
      cam=dict(p=[.08, 1.2, -.78, .06, 1.12, -.98], l=[.06, 1.08, -1.75], c='pico'))
plano(136, env=B, luz='interiorDia', fx=['notif'], trans='chicote', cena='CHI · CEN-62 · C01 · notificação chega (V04)',
      cam=dict(p=[.55, 1.78, -2.0, .15, 1.58, -2.65], l=[.1, 1.48, -3.47], c='pico'))
plano(141, env=B, luz='interiorDia', fx=['limpa'], cena='CEN-62 · C07 · E03 → comemora (V10) · M09 celular',
      acoes=[dict(RF, x=.4, z=-2.4, exp='espanto', pose='segurando', prop='celular'), dict(p='rafael', kw=143, exp='feliz', pose='comemora')],
      cam=dict(p=[.95, 1.85, .9, .85, 1.82, .5], l=[.45, 1.6, -2.4], c='pico'))
plano(145, env=B, luz='interiorDia', fx=['vendido'], cena='CEN-62 · C05 · E03 → piscada · M09 · prateleira com VENDIDO',
      acoes=[dict(CORTA, exp='feliz'), CA, dict(p='rafael', kw=151, exp='piscada')],
      cam=dict(p=[-1.2, 1.9, 1.8, 1.4, 1.9, 1.8], l=[-1.8, 1.6, -2.9, 2.25, 1.45, -2.3], c='pico'))
# ---------------- Bloco 8: fecho (59,6–70,4 s) ----------------
plano(154, env=B, luz='interiorDia', fx=['vendido'], cena='CEN-62 · C04 · E03/E16 coro feliz · M09',
      acoes=[dict(ESP[0], exp='feliz'), dict(ESP[1], exp='feliz', look=1), dict(ESP[2], exp='feliz', look=-1)],
      cam=dict(p=[1.0, 2.7, 1.1, 1.4, 1.7, .9], l=[-4.0, 1.0, .85, -4.0, 1.05, .85], c='pico'))
plano(158, env=B, luz='interiorDia', fx=['vendendo'], cena='CEN-62 · C01 · FX produtos vendidos (V08) + VENDIDO (V11)',
      cam=dict(p=[-2.9, 2.0, .5, -2.9, 1.95, -.6], l=[-2.9, 1.9, -3.7], c='pico'))
plano(165, env=B, luz='interiorDia', fx=['vendido'], cena='CEN-62 · C11 · E03 · M03 punho (V10)',
      acoes=[dict(RF, x=.2, z=-2.4, exp='feliz', pose='cintura'), dict(p='rafael', kw=167, pose='punho', exp='determinado')],
      cam=dict(p=[.6, .75, .3, .7, .85, -.2], l=[.2, 1.9, -2.4], c='pico'))
plano(169, env=B, luz='interiorDia', fx=['cta'], ft=[173, 177, 179], cena='CEN-62 · C01 · E03 · M03 aponta · tela: 7 dias grátis (V11) · Saiba mais',
      acoes=[dict(RF, x=-.8, z=-2.75, exp='feliz', pose='apontando', look=1)],
      cam=dict(p=[-.15, 1.8, .5, .1, 1.52, -2.4], l=[-.35, 1.5, -3.2, .1, 1.45, -3.47], c='pico'))

# ---------------- tempos ----------------
ini = [0.0 if p['w0'] == 0 else round(WD[p['w0']]['s'] - .04, 3) for p in P]
fins = ini[1:] + [FIM]
ROT = []
for k, p in enumerate(P):
    t0, t1 = ini[k], fins[k]
    w1 = P[k + 1]['w0'] if k + 1 < len(P) else len(WD)
    fala = ' '.join(x for x in (palavra(i) for i in range(p['w0'], w1)) if x)
    # curva de câmera pela tabela da biblioteca (09-curvas-de-movimento: "Onde usar")
    cc = next((c for c in p['cena'].replace('·', ' ').split() if c in CAMV), None)
    if cc: p['cam'] = dict(p['cam'], c=CAMV[cc])
    p['cena'] = p['cena'] + ' · ' + p['cam']['c']
    s = {k2: v for k2, v in p.items() if k2 not in ('w0',)}
    s['dur'] = round(t1 - t0, 3); s['t0'] = t0; s['cap'] = []; s['fala'] = fala
    if 'ft' in s: s['ft'] = [round(WD[i]['s'] - t0, 3) for i in s['ft']]
    s.setdefault('acoes', [])
    for a in s['acoes']:
        if 'kw' in a: a['t'] = round(max(.01, WD[a.pop('kw')]['s'] - t0 - .02), 3)
    ROT.append(s)
(AQUI / 'roteiro.json').write_text(json.dumps(ROT, ensure_ascii=False, indent=0))
print(len(ROT), 'planos; menor', min(r['dur'] for r in ROT), 'maior', max(r['dur'] for r in ROT))
for i, r in enumerate(ROT):
    print(f"{i:2d} {r['t0']:6.2f} {r['dur']:.2f} {r['env']:10s} {r['fala']}")
