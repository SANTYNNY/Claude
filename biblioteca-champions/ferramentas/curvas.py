"""Curvas de velocidade V01–V17 em Python: as MESMAS de cerebro/7-motor/ferramentas/curvas.js.
Estudo: cerebro/3-movimento/09-curvas-de-movimento.md (imagem curvas-velocidade-estudo.webp).
Cada curva é o GRÁFICO DE VELOCIDADE (velocidade × tempo, 0→1); a posição é a integral normalizada.
Uso:  from curvas import V;  pos = V('V02', u)   # u = tempo normalizado 0→1, devolve posição 0→1
      seg_v('V10', t, a, b)                       # a curva aplicada no trecho [a, b] de t"""
import math, numpy as np

def _lor(t, c, w): return 1 / (1 + ((t - c) / w) ** 2)
def _gau(t, c, w): return np.exp(-(((t - c) / w) ** 2))
def _ap(t, c, wl, wr, k=_lor): return np.where(t < c, k(t, c, wl), k(t, c, wr))
def _zero(v):
    a, b = v(np.array(0.0)), v(np.array(1.0))
    return lambda t: np.maximum(0, v(t) - ((1 - t) * a + t * b))

VEL = {
    'V01': ('Pico agudo', _zero(lambda t: _lor(t, .5, .035))),
    'V02': ('Pico', _zero(lambda t: _lor(t, .5, .1))),
    'V03': ('Arranque tardio', _zero(lambda t: _ap(t, .86, .14, .035))),
    'V04': ('Freio longo', _zero(lambda t: _ap(t, .22, .06, .16))),
    'V05': ('Sino assimétrico', lambda t: np.where(t < .33, np.sin(np.pi / 2 * t / .33), .5 + .5 * np.cos(np.pi * (t - .33) / .67))),
    'V06': ('Seno', lambda t: np.sin(np.pi * t)),
    'V07': ('Chegada macia', _zero(lambda t: np.where(t < .26, _gau(t, .26, .1), _lor(t, .26, .15)))),
    'V08': ('Acelera até o impacto', lambda t: t),
    'V09': ('Sai embalado', lambda t: 1 - t * t),
    'V10': ('Estalo', lambda t: np.exp(-6 * t)),
    'V11': ('Estalo que passa e volta', lambda t: (1 - t) ** 2 - .13 * _gau(t, .88, .075)),
    'V12': ('Constante', lambda t: np.ones_like(t)),
    'V13': ('Avança e respira', _zero(lambda t: _gau(t, .29, .13) + _gau(t, .62, .115))),
    'V14': ('Dois estalos', _zero(lambda t: _lor(t, .27, .035) + _lor(t, .72, .035))),
    'V15': ('Três estalos', _zero(lambda t: _lor(t, .17, .02) + _lor(t, .5, .02) + _lor(t, .83, .02))),
    'V16': ('Dois estalos com pausa longa', _zero(lambda t: _lor(t, .21, .022) + _lor(t, .79, .022))),
    'V17': ('Chega e assenta', _zero(lambda t: _lor(t, .28, .05) + .1 * _gau(t, .7, .1))),
}
N = 2048
_T = np.linspace(0, 1, N + 1)
TABELA = {}
for k, (_, v) in VEL.items():
    y = v(_T).astype(float); P = np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2)]); TABELA[k] = P / P[-1]

def V(nome, u):
    """Posição (0→1) da curva no tempo normalizado u (0→1). Fora de [0,1] fica preso nas pontas."""
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    x = u * N; i = int(x); P = TABELA[nome]
    return float(P[i] + (P[i + 1] - P[i]) * (x - i))
def seg_v(nome, t, a, b):
    return V(nome, (t - a) / (b - a)) if b > a else float(t >= a)

if __name__ == '__main__':      # conferência: mesmos números do 09-curvas (pico e trecho 5%→95%)
    for k in VEL:
        P = TABELA[k]; y = VEL[k][1](_T)
        print(k, VEL[k][0].ljust(30), 'pico %.2f' % _T[int(np.argmax(y))], '5%%→95%%: %.2f → %.2f' % (_T[np.searchsorted(P, .05)], _T[np.searchsorted(P, .95)]))
