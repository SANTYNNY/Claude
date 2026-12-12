"""Curvas de velocidade V01-V17 em Python (mesma definição de cerebro/7-motor/ferramentas/curvas.js).
f(codigo, u) devolve a posição 0->1 para o tempo normalizado u. V12 (constante) é proibida em personagem e câmera."""
import math
import numpy as np

lor = lambda t, c, w: 1 / (1 + ((t - c) / w) ** 2)
gau = lambda t, c, w: math.exp(-(((t - c) / w) ** 2))
ap = lambda t, c, wl, wr: lor(t, c, wl) if t < c else lor(t, c, wr)


def zero(v):
    a, b = v(0), v(1)
    return lambda t: max(0.0, v(t) - ((1 - t) * a + t * b))


VEL = {
    'V01': zero(lambda t: lor(t, .5, .035)),
    'V02': zero(lambda t: lor(t, .5, .1)),
    'V03': zero(lambda t: ap(t, .86, .14, .035)),
    'V04': zero(lambda t: ap(t, .22, .06, .16)),
    'V05': lambda t: math.sin(math.pi / 2 * t / .33) if t < .33 else .5 + .5 * math.cos(math.pi * (t - .33) / .67),
    'V06': lambda t: math.sin(math.pi * t),
    'V07': zero(lambda t: gau(t, .26, .1) if t < .26 else lor(t, .26, .15)),
    'V08': lambda t: t,
    'V09': lambda t: 1 - t * t,
    'V10': lambda t: math.exp(-6 * t),
    'V11': lambda t: (1 - t) ** 2 - .13 * gau(t, .88, .075),
    'V12': lambda t: 1.0,
    'V13': zero(lambda t: gau(t, .29, .13) + gau(t, .62, .115)),
    'V14': zero(lambda t: lor(t, .27, .035) + lor(t, .72, .035)),
    'V15': zero(lambda t: lor(t, .17, .02) + lor(t, .5, .02) + lor(t, .83, .02)),
    'V16': zero(lambda t: lor(t, .21, .022) + lor(t, .79, .022)),
    'V17': zero(lambda t: lor(t, .28, .05) + .1 * gau(t, .7, .1)),
}
N = 2048
_TAB = {}
for k, v in VEL.items():
    vals = np.array([v(i / N) for i in range(N + 1)])
    P = np.concatenate([[0], np.cumsum((vals[:-1] + vals[1:]) / 2)])
    _TAB[k] = P / P[-1]


def f(code, u):
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    x = u * N; i = int(x); P = _TAB[code]
    return float(P[i] + (P[i + 1] - P[i]) * (x - i))


def anim(code, t, t0, t1, a, b):
    """valor entre a e b animado pela curva code no intervalo [t0,t1]"""
    u = (t - t0) / (t1 - t0)
    return a + (b - a) * f(code, u)
