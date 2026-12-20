#!/usr/bin/env python3
"""Vídeo-demonstração dos movimentos de câmera novos (C16–C25) e do realce de imagem.
Gera build/roteiro.json (sem narração): um plano por movimento, com a legenda dizendo o código."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
B = dict(p='onodaB', vis=True, pose='segurando', prop='rifle')
P = []
def plano(dur, cap, **k):
    k['dur'] = dur; k['cap'] = [[.05, cap]]; k.setdefault('acoes', []); P.append(k)

# C20 drone que mergulha: do alto da selva até a altura do rosto (V05 + lente que fecha)
plano(2.6, 'DRONE', env='selva', luz='dia', fx=['limpa'], cena='C20 · V05',
      acoes=[dict(B, x=0, z=-2.6, exp='desconfiado')],
      cam=dict(p=[2, 26, 18, .2, 1.9, 1.6], l=[0, 0, -12, 0, 1.6, -2.6], c='V05', fov=[62, 42]))
# C16 corredor baixo grande-angular: câmera a 40 cm do chão, lente 80°, avançando
plano(2.2, 'LENTE ABERTA', env='selva', luz='dia', fx=['limpa'], cena='C16 · V02',
      acoes=[dict(B, x=0, z=-2.6, exp='determinado')],
      cam=dict(p=[-.1, .35, .6, 0, .45, -.7], l=[0, 1.5, -2.6], c='V02', fov=80))
# C17 primeiro plano desfocado + C18 troca de foco: folhas a 70 cm, o foco vai delas para o personagem
plano(2.6, 'TROCA DE FOCO', env='selva', luz='dia', fx=['limpa', 'ppFolhas'], cena='C17 · C18 · V07',
      acoes=[dict(B, x=0, z=-2.6, exp='preocupado', look=-1)],
      cam=dict(p=[.2, 1.7, .6, .1, 1.7, .3], l=[0, 1.6, -2.6], c='V07', foco=[.75, 3.0], ab=1.6))
# C19 grua em arco: sobe por cima e desce do outro lado
plano(2.6, 'GRUA EM ARCO', env='selva', luz='dia', fx=['limpa'], cena='C19 · V03',
      acoes=[dict(B, x=0, z=-2.6, exp='desconfiado')],
      cam=dict(p=[-3.4, 1.2, .4, 3.4, 1.3, .4], m=[0, 5.5, 2.4], l=[0, 1.4, -2.6], c='V03', fov=50))
# contraluz: personagem na frente do sol baixo (raios + reflexo de lente)
plano(2.6, 'CONTRALUZ', env='fazenda', luz='alvorada', cena='C15 · V02 · sol',
      acoes=[dict(p='onodaV', vis=True, x=.4, z=-2.4, exp='feliz', pose='parado')],
      cam=dict(p=[3.8, .7, -.5, 3.3, .8, -.9], l=[-.2, 2.3, -2.7], c='V02', fov=60))
# C25 close grande-angular + C21 holandesa
plano(2.2, 'CLOSE TORTO', env='selva', luz='dia', fx=['limpa'], cena='C25 · C21 · V04',
      acoes=[dict(B, x=0, z=-2.6, exp='espanto')],
      cam=dict(p=[0, 1.72, -1.25, 0, 1.73, -1.55], l=[0, 1.66, -2.6], c='V04', fov=74, roll=[-2, -9]))
# C22 zoom de vertigem: a câmera chega perto enquanto a lente abre (o fundo "estica")
plano(2.6, 'VERTIGEM', env='selva', luz='dia', fx=['limpa'], cena='C22 · V02',
      acoes=[dict(B, x=0, z=-2.6, exp='espanto')],
      cam=dict(p=[0, 1.75, 2.2, 0, 1.75, -1.0], l=[0, 1.6, -2.6], c='V02', fov=[24, 66]))
# C23 vista de cima com giro lento
plano(2.4, 'DE CIMA', env='selva', luz='dia', fx=['limpa'], cena='C23 · V02',
      acoes=[dict(B, x=0, z=-2.6, exp='desconfiado')],
      cam=dict(p=[0, 6.5, 1.2, 0, 5.2, .6], l=[0, .8, -2.6], c='V02', arc=[-20, 20], fov=50))
# C24 por cima do ombro: um personagem de perto, na beira do quadro, e o outro no foco
plano(2.4, 'POR CIMA DO OMBRO', env='livraria', luz='interior', cena='C24 · V07',
      acoes=[dict(p='suzuki', vis=True, x=-.3, z=.2, exp='neutro', pose='parado', look=1),
             dict(p='taniguchi', vis=True, x=.35, z=-1.6, exp='feliz', pose='cintura', look=-1)],
      cam=dict(p=[.1, 1.72, 1.5, 0, 1.7, 1.3], l=[.3, 1.6, -1.6], c='V07', fov=44, ab=1.6))
# noite: janelas acesas com brilho, órbita C03
plano(2.6, 'NOITE', env='selva', luz='noite', fx=['janelas'], cena='C03 · V03 · bloom',
      g={'morador': [[-6.2, -18.6], [-2.4, -21.4], [2.8, -19.6]]},
      cam=dict(p=[0, 2.2, -10, 0, 2.2, -10], l=[0, 1.6, -20], c='V03', arc=[-18, 18], fov=55))
# interior: livraria, fundo desfocado
plano(2.2, 'INTERIOR', env='livraria', luz='interior', cena='C07 · V07',
      acoes=[dict(p='taniguchi', vis=True, x=0, z=-1.4, exp='feliz', pose='cintura')],
      cam=dict(p=[.5, 1.7, 1.1, .2, 1.7, .5], l=[0, 1.6, -1.4], c='V07', ab=1.8))
# fazenda no pôr do sol: céu novo + sol
plano(2.8, 'PÔR DO SOL', env='fazenda', luz='alvorada', cena='C04 · V05',
      acoes=[dict(p='onodaV', vis=True, x=.4, z=-2.4, exp='feliz', pose='parado')],
      cam=dict(p=[-3, 1.2, 5, -1.4, 2.2, 3.2], l=[0, 2.4, -10, .3, 1.5, -2.4], c='V05', fov=55, arc=[0, -14]))

t = 0
for s in P:
    s['t0'] = round(t, 3); t += s['dur']
(AQUI / 'roteiro.json').write_text(json.dumps(P, ensure_ascii=False, indent=0))
print(len(P), 'planos', round(t, 2), 's')
for i, s in enumerate(P):
    print(i, s['t0'], s['cap'][0][1])
