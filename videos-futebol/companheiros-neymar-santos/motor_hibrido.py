"""Prévia v3 (0:00-1:03) de "Haaland: a gaiola de ouro".
Pedido do usuário depois da v2:
  - a maior parte ilustrada com VÍDEO normal (lances) e FOTO do que está sendo falado;
  - a animação de colagem (papel, adesivos, máquina de escrever, carimbos) só em alguns trechos, como no modelo;
  - jogador em PNG do tamanho da tela (de baixo até perto do topo);
  - abertura sem a foto da gaiola: vídeo do Haaland;
  - logo do canal (com estrelas) no canto.
Reaproveita o motor da v2 (motor_colagem.py).
Uso: python3 motor_hibrido.py <pasta_recortes> <saida.mp4> [t1,t2,... | parte:i:j]
"""
import sys
from motor_colagem import *          # motor, texturas, elementos de colagem e planos de colagem da v2
import motor_colagem as v2

LOGO_P = os.path.join(IMG, 'LOGO_canetando_extraida.png')

# ---------------- vídeo em tela cheia (sem zoom: a marca d'água dos canais fica inteira) ----------------
def cheio(nome, ini, tl, dur=3.0, quente=1.0, pbk=0.0):
    fr, fps = clip(nome, ini, dur, 1920)
    q = fr[min(int(max(tl, 0) * fps), len(fr) - 1)]
    if q.shape[0] != H: q = cv2.resize(q, (W, H))
    if pbk: q = pb(q, pbk)
    return grade(q, sat=1.25, c=1.08, quente=quente, bloom=0.25)

def cortes(t0, t, lista, quente=1.0):
    """lista = [(dur, nome, ini), ...] — cortes secos em sequência."""
    tl = t - t0
    for d, nome, ini in lista:
        if tl < d: return cheio(nome, ini, tl, d + 0.2, quente)
        tl -= d
    d, nome, ini = lista[-1]; return cheio(nome, ini, d, d + 0.2, quente)

def legenda(f, t, t0, txt, sub=None, x=110, y=900):
    """Rótulo do modelo sobre vídeo: caixa amarela com texto preto + linha branca em faixa preta."""
    if t < t0: return f
    k = oexpo((t - t0) / 0.25)
    g = rotulo(txt, 70, F_COND, PRETO); h, w = g.shape[:2]
    box = np.zeros((h + 6, w + 30, 4), np.uint8); box[..., :3] = AMAR; box[..., 3] = 255
    box = alpha_over(box, np.pad(g, ((0, 6), (15, 15), (0, 0))))
    rev = max(1, int(box.shape[1] * k)); colar(f, box[:, :rev], x + rev / 2, y, 1.0)
    if sub:
        k2 = oexpo((t - t0 - 0.15) / 0.25)
        if k2 > 0:
            g2 = rotulo(sub, 40, F_BEBAS, BRANCO); bar = np.zeros((g2.shape[0] + 4, g2.shape[1] + 24, 4), np.uint8); bar[..., 3] = 235
            bar = alpha_over(bar, np.pad(g2, ((0, 4), (12, 12), (0, 0))))
            rv = max(1, int(bar.shape[1] * k2)); colar(f, bar[:, :rv], x + rv / 2, y + h / 2 + 32, 1.0)
    return f

# ---------------- recorte do tamanho da tela ----------------
_gr = {}
def grande(nome, alt, cinza=False, borda=16):
    key = (nome, alt, cinza)
    if key in _gr: return _gr[key]
    a = ler(os.path.join(CUT, nome + '.png'))
    ys, xs = np.where(a[..., 3] > 30); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = alt / a.shape[0]
    a = cv2.resize(a, (int(a.shape[1] * s), alt), interpolation=cv2.INTER_LANCZOS4)
    if s > 1.2:  # nitidez depois de ampliar
        b = cv2.GaussianBlur(a[..., :3], (0, 0), 1.4)
        a[..., :3] = np.clip(a[..., :3].astype(np.float32) * 1.6 - b.astype(np.float32) * 0.6, 0, 255).astype(np.uint8)
    if cinza: a[..., :3] = pb(a[..., :3], 1.0)
    _gr[key] = adesivo(a, borda); return _gr[key]

def subir(f, t, t0, rgba, x, alt, base=H + 30):
    """Recorte grande entra subindo da borda de baixo (V11) e depois cresce devagar (V02)."""
    if t < t0: return f
    k = oexpo((t - t0) / 0.32)
    s = (1.06 - 0.06 * k) * (1 + 0.035 * io((t - t0 - 0.32) / 3))
    cy = base - rgba.shape[0] * s / 2 + (1 - k) * 260
    return colar(f, rgba, x, cy, s, 0, cl((t - t0) / 0.12))

# ---------------- planos ----------------
def Q_abre(t, tl):  # 0.00-1.05  Haaland de perto (vídeo)
    f = cheio('V03', 2031.6, tl, 1.3)
    return desfocar(f, 18 * (1 - ocub(tl / 0.3)))

def Q_maior(t, tl):  # 1.05-2.80  lances
    f = cortes(1.05, t, [(0.55, 'V03', 75.0), (0.55, 'V03', 886.6), (0.65, 'V03', 1138.6)])
    return legenda(f, t, 1.25, 'O MAIOR CENTROAVANTE DO MUNDO')

def Q_preso(t, tl):  # 2.80-3.90  PRESO atrás do recorte gigante
    f = mesa('vermelho', 0, 0, 1.0 + 0.03 * io(tl / 1.1))
    f = maquina(f, t, 2.82, 'O MAIOR CENTROAVANTE DO MUNDO ESTÁ', 60, 28, (255, 225, 220), 70)
    f = gigante(f, t, 3.06, 'PRESO.', W / 2, H * 0.42, 500, BRANCO, 0.035, mundo=False, sombra=True)
    f = subir(f, t, 2.80, grande('F01', 960), W * 0.5, 960)
    dx, dy = tremer(t, 3.06, 22); return deslocar(f, dx, dy)

def Q_renovou(t, tl):  # 12.18-14.50  troféu (vídeo 1080p)
    f = cheio('V04', 17.4, tl, 2.6)
    return legenda(f, t, 12.4, 'RENOVOU COM O CITY', 'JANEIRO DE 2025')

def Q_2034(t, tl):  # 14.50-16.72  recorte gigante com a camisa 2034
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (2.2, 20, 0, 1.03)])
    f = mesa('marinho', ox, oy, z)
    f = maquina(f, t, 14.52, 'ERLING HAALAND · CONTRATO', 46, 26, (220, 225, 240))
    f = subir(f, t, 14.5, grande('F02b', 970), W * 0.33, 970)
    f = gigante(f, t, 14.86, 'ATÉ', W * 0.72, H * 0.30, 150, BRANCO, 0.04, mundo=False, sombra=True)
    f = gigante(f, t, 15.0, '2034', W * 0.72, H * 0.58, 380, AMAR, 0.06, mundo=False, sombra=True)
    return f

def Q_longos(t, tl):  # 18.32-21.56  lances + rótulo
    f = cortes(18.32, t, [(1.1, 'V03', 252.6), (1.1, 'V03', 2027.4), (1.04, 'V03', 1199.6)])
    f = legenda(f, t, 18.4, 'UM DOS CONTRATOS', None, 110, 840)
    return legenda(f, t, 19.5, 'MAIS LONGOS DA HISTÓRIA', 'PREMIER LEAGUE', 110, 945) if t >= 19.5 else f

def Q_soque(t, tl):  # 25.70-27.42  despedida do Guardiola (vídeo)
    f = cheio('V10', 38.0, tl, 1.9)
    f = zoom_blur(f, max(0, 1 - tl / 0.3) * 3)
    return flash(f, t, 25.7, 0.2, 0.8)

def Q_pep(t, tl):  # 27.42-28.88  Guardiola gigante no mural
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (1.46, 30, 0, 1.03)])
    f = mesa('cortica', ox, oy, z)
    f = maquina(f, t, 27.44, 'PEP GUARDIOLA · 2016-2026', 46, 26, (30, 20, 14))
    f = subir(f, t, 27.42, grande('F21', 1030), W * 0.36, 1030)
    return postit(f, t, 27.6, ['foi', 'embora'], 430, -60, -6, 320)

def Q_metade(t, tl):  # 28.88-30.74  vídeo
    f = cheio('V10', 29.0, tl, 2.1, pbk=0.3)
    return legenda(f, t, 29.0, 'METADE DO TIME FOI JUNTO')

def Q_hoje(t, tl):  # 36.14-38.42  lances (Salzburg / Dortmund)
    f = cortes(36.14, t, [(1.16, 'V01', 405.0), (1.12, 'V02', 151.6)])
    return flash(f, t, 36.14, 0.25, 0.9)

def Q_dono(t, tl):  # 38.42-40.70  meditação gigante no tapete de corte
    ox, oy, z = caminho(tl, [(0, 0, 0, 1.0), (2.28, 20, -10, 1.04)])
    f = mesa('tapete', ox, oy, z)
    f = maquina(f, t, 38.44, 'HOJE', 46, 30, (235, 245, 238))
    f = subir(f, t, 38.42, grande('F05', 860), W * 0.5, 860, H - 70)
    if t >= 39.26: f = por(f, marca_texto('DONO DA PRÓPRIA CARREIRA', 76), 0, 420, 1.0, -2, cl((t - 39.26) / 0.1))
    return f

def Q_inscreve(t, tl):  # 45.18-48.44  Haaland apontando + animação do usuário
    ox, oy, z = caminho(tl, [(0, 0, -20, 1.0), (3.26, 0, 10, 1.03)])
    f = mesa('kraft', ox, oy, z)
    f = maquina(f, t, 45.2, 'ANTES DE CONTINUAR')
    f = subir(f, t, 45.18, grande('F08', 980), W * 0.24, 980)
    fr, fps = clip('inscreva', 0, 9.2, 1920)
    q = fr[min(int((tl + 1.4) * fps), len(fr) - 1)]
    return colar(f, chroma(q), W * 0.68, H / 2 + 240, 0.92)

def Q_molde(t, tl):  # 52.98-54.36  foto do Molde
    f = grade(cobrir(F03, 1.05 + 0.08 * io(tl / 1.4), 0.48, 0.2))
    return legenda(f, t, 53.1, 'MOLDE', 'NORUEGA · 2017')

def Q_salzburg(t, tl):  # 54.36-57.16  lances do Salzburg
    f = cheio('V01', 155.0, tl, 3.0)
    return legenda(f, t, 54.88, 'NUNCA TINHA SE PRENDIDO', 'SALZBURG · 2019')

def Q_responsavel(t, tl):  # 57.16-59.22  Raiola gigante em P&B
    f = mesa('preto', 0, 0, 1.0 + 0.04 * io(tl / 2))
    f = maquina(f, t, 57.2, 'O HOMEM POR TRÁS DE TUDO', 46, 26, (220, 220, 220))
    f = gigante(f, t, 57.3, 'O RESPONSÁVEL', W / 2, H * 0.17, 170, BRANCO, 0.035, mundo=False, sombra=True)
    return subir(f, t, 57.16, grande('F06', 760, cinza=True), W * 0.5, 760, H + 120)

PLANOS = [
    (0.00, 1.05, Q_abre), (1.05, 2.80, Q_maior), (2.80, 3.90, Q_preso), (3.90, 6.86, v2.P_mesa1),
    (6.86, 8.90, v2.P_papel), (8.90, 9.90, v2.P_assinou), (9.90, 12.18, v2.P_2025), (12.18, 14.50, Q_renovou),
    (14.50, 16.72, Q_2034), (16.72, 18.32, v2.P_9anos), (18.32, 21.56, Q_longos), (21.56, 25.70, v2.P_porta),
    (25.70, 27.42, Q_soque), (27.42, 28.88, Q_pep), (28.88, 30.74, Q_metade), (30.74, 36.14, v2.P_condenado),
    (36.14, 38.42, Q_hoje), (38.42, 40.70, Q_dono), (40.70, 42.72, v2.P_gaiola), (42.72, 45.18, v2.P_saida),
    (45.18, 48.44, Q_inscreve), (48.44, 52.98, v2.P_timeline), (52.98, 54.36, Q_molde), (54.36, 57.16, Q_salzburg),
    (57.16, 59.22, Q_responsavel), (59.22, 63.0, v2.P_raiola),
]

# ---------------- acabamento: logo do canal no canto ----------------
LOGO = com_sombra(com_sombra(encolher(ler(LOGO_P), 200), 3, 1, 2, 0.9), 10, 0, 3, 0.6)
def acabar3(f, t, i):
    dx, dy = mao(t, 2.5); f = deslocar(f, dx, dy)
    g = cv2.resize(GRAO[i % 6], (W, H))[..., None]
    f = np.clip(f.astype(np.float32) + g, 0, 255).astype(np.uint8)
    return colar(f, LOGO, W - 135, 78, 1.0, 0, a=0.95)

def quadro3(t, i=0):
    for a, b, fn in PLANOS:
        if a <= t < b: return acabar3(fn(t, t - a), t, i)
    a, b, fn = PLANOS[-1]; return acabar3(fn(t, t - a), t, i)

if __name__ == '__main__':
    arg = sys.argv[3] if len(sys.argv) > 3 else None
    n = int(DUR * FPS)
    if arg and arg.startswith('parte:'):
        _, a, b = arg.split(':'); idx = range(int(a), min(int(b), n))
    elif arg:
        for ts in arg.split(','):
            Image.fromarray(quadro3(float(ts))).save(f'{OUT}_{ts}.jpg', quality=88)
        sys.exit()
    else: idx = range(n)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for k, i in enumerate(idx):
        p.stdin.write(quadro3(tempo(i), i).tobytes())
        if k % 150 == 0: print(f'{k}/{len(idx)}', flush=True)
    p.stdin.close(); p.wait()
