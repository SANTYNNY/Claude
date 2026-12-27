#!/usr/bin/env python3
"""Estudo de corpo, física e luz (vida.js) para aprovação: sem narração, planos de duração fixa.
Cada plano cita CEN · C · V · E · M · FX (11-corpo-fisica-luz.md)."""
import json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
H = lambda p, **k: dict(dict(p=p, vis=True, pose='parado'), **k)
P = []
def plano(dur, cap, **k):
    k['dur'] = dur; k['cap'] = [[.15, cap]]; k.setdefault('acoes', []); k['cam'] = dict(dict(recuo=1.0), **k['cam']); P.append(k)
TRI, INV = 'tribunal', 'inverno'
plano(4.0, 'ambiente quente', env='tribunal', luz=TRI, clima='quente', fx=['tribunal'], cena='CEN-161 · clima quente · C02 push-in com holandesa (V04) · Seu Otávio sentado sob a luminária (M32) · Bruno triste ao lado (M38, E19) · FX60',
      acoes=[H('otavio', x=.4, z=-.4, exp='tedio', pose='sentado', look=0), H('bruno', x=1.9, z=-.8, exp='triste', pose='triste', look=-1)],
      cam=dict(p=[1.4, 1.65, 4.8, 1.2, 1.6, 4.1], l=[.8, 1.15, -.5], fov=50, roll=4, c='V04'))
plano(3.0, 'sentando', env='tribunal', luz=TRI, clima='quente', fx=['tribunal'], cena='CEN-161 · C07 (V07) · Bruno senta na cadeira (M31: inclina, desce, assenta com V05 → V09) · Lia olha · E01',
      acoes=[H('bruno', x=-.3, z=-.2, exp='neutro', pose='parado', look=0), dict(p='bruno', t=.7, pose='sentando', exp='alivio'), H('lia', x=1.3, z=-.6, exp='neutro', look=-1)],
      cam=dict(p=[.6, 1.5, 4.8, .55, 1.45, 4.3], l=[.5, 1.15, -.4], fov=50, c='V07'))
plano(3.5, 'triste · chorando · desesperado', env='tribunal', luz=TRI, clima='quente', fx=['tribunal'], cena='CEN-161 · C06 (V07) · expressões ligadas à cena: E19 triste, E20 chorando, E21 desesperado (M39 mãos na cabeça)',
      acoes=[H('lia', x=-1.05, z=-.4, exp='triste', pose='triste'), H('nico', x=0, z=-.2, exp='chorando', pose='triste', s=.86), H('bruno', x=1.05, z=-.4, exp='desesperado', pose='desesperado')],
      cam=dict(p=[0, 1.6, 6.4, 0, 1.55, 5.8], l=[0, 1.2, -.3], fov=46, c='V07'))
plano(3.5, 'correr e andar sem escorregar', env='bairro', luz=INV, clima='sol', fx=['limpa'], cena='CEN-159 · C05 travelling (V17) · Nico corre (M27) e Lia anda sozinha (M40: passo pela distância, sem walk)',
      acoes=[H('nico', x=1.5, z=-.9, exp='determinado', pose='correndo', vx=-1.6, look=-1, s=.86, cv='V05'), H('lia', x=1.4, z=.4, exp='neutro', vx=-1.0, look=-1, cv='V05')],
      cam=dict(p=[1.4, 1.5, 5.4, -2.3, 1.5, 5.4], l=[1.2, 1.1, -.4, -2.5, 1.1, -.4], fov=48, c='V17'))
plano(2.6, 'pulo com gravidade', env='bairro', luz=INV, clima='sol', fx=['limpa'], cena='CEN-159 · C16 lente baixa (V02) · Bruno pula (M35: agacha 0,2 s, impulso V08, parábola g = 9,8, amortece V09) · E15',
      acoes=[H('bruno', x=2.5, z=-.8, exp='determinado', pose='parado', look=0), dict(p='bruno', t=.4, pose='pulando', exp='feliz')],
      cam=dict(p=[3.6, .55, 3.6, 3.5, .55, 3.2], l=[2.5, 1.7, -.8], fov=56, c='V02'))
plano(2.6, 'puxando a corda', env='bairro', luz=INV, clima='sol', fx=['limpa'], cena='CEN-159 · C07 (V07) · Bruno puxa a corda mão sobre mão (M36), corpo contra a corda · E08',
      acoes=[H('bruno', x=2.2, z=-.8, exp='esforco', pose='puxando_corda', look=1)],
      cam=dict(p=[3.0, 1.5, 4.4, 2.95, 1.48, 4.0], l=[2.8, 1.2, -.8], fov=48, c='V07'))
plano(2.8, 'deitando', env='bairro', luz=INV, clima='sol', fx=['limpa'], cena='CEN-159 · C02 (V04) · Nico se agacha e deita (M34) · E17',
      acoes=[H('nico', x=2.8, z=-.6, exp='tedio', pose='parado', s=.86), dict(p='nico', t=.5, pose='deitando'), dict(p='nico', t=1.7, exp='sono')],
      cam=dict(p=[2.6, 1.4, 4.2, 2.5, 1.3, 3.8], l=[2.0, .75, -.6], fov=46, c='V04'))
plano(3.2, 'algo chegando: a sombra cresce', env='bairro', luz=INV, clima='sol', fx=['limpa'], cena='CEN-159 · C23 de cima (V02) · caixa cai com gravidade; a sombra no chão cresce e escurece ao se aproximar (FX57); o morador olha para cima E01 → E04',
      acoes=[H('morador', x=2.6, z=-.6, exp='neutro', look=1), dict(p='morador', t=1.0, exp='choque', pose='encolhido')],
      vida=dict(queda=dict(x=3.9, z=-.7, de=16, t=.2, tam=1.0)),
      cam=dict(p=[5.6, 3.8, 3.6, 5.4, 3.6, 3.3], l=[3.2, .4, -.7], fov=50, c='V02'))
plano(3.0, 'líquido correndo', env='bairro', luz=INV, clima='sol', fx=['limpa', 'rio'], cena='CEN-159 · C16 lente baixa rente ao líquido (V02) · rio de melaço corre pela rua (FX58: corrente, ondulação, reflexo)',
      acoes=[H('lia', x=2.2, z=-.1, exp='espanto', look=-1)],
      cam=dict(p=[4.2, 1.9, 2.4, 3.8, 1.7, 2.1], l=[.6, .2, -1.9], fov=56, c='V02'))
plano(4.2, 'meteoro: a noite se acende', env='bairro', luz=INV, clima='noite', fx=['limpa'], cena='CEN-159 noite · C22 (V02) · meteoro risca o céu e ilumina a rua e os personagens (FX56); clarão no impacto (FX55) · E16',
      acoes=[H('lia', x=3.0, z=-1.2, exp='espanto', look=-1), H('nico', x=3.4, z=.2, exp='choque', s=.86, look=-1)],
      vida=dict(meteoro=dict(de=[-40, 34, -38], para=[-34, 5, 22], t=.4, dur=2.6, impacto=True, luz=12)),
      cam=dict(p=[8.5, 1.1, -.4, 8.8, .9, -.4], l=[-6.0, 5.5, -.4], fov=64, c='V02'))
plano(4.0, 'boate', env='tribunal', luz=TRI, clima='boate', fx=['tribunal'], cena='CEN-161 como boate · C21 holandesa (V04) · canhões coloridos varrendo, globo, névoa; personagens tingidos pela cor que passa (FX59) · E03',
      acoes=[H('lia', x=-1.2, z=.2, exp='feliz', pose='comemora'), H('bruno', x=.4, z=-.2, exp='feliz', pose='pulando_ciclo'), H('nico', x=1.7, z=.4, exp='feliz', pose='acenando', s=.86)],
      cam=dict(p=[.2, 1.7, 6.2, .1, 1.65, 5.6], l=[.2, 1.6, .2], fov=52, roll=-5, c='V04'))
t = 0.0
for p in P:
    p['t0'] = round(t, 3); t += p['dur']
    for a in p['acoes']:
        a.setdefault('t', 0)
(AQUI / 'roteiro.json').write_text(json.dumps(P, ensure_ascii=False, indent=0))
print(len(P), 'planos', round(t, 1), 's')
