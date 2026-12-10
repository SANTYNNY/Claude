"""Prévia: arte sentada (folhas novas) posta no sofá 3D pelo esqueleto do boneco: cabeça no topo projetado,
sola no chão projetado; a vista (frente / 3/4 / lado / costas) sai do ângulo do personagem com a câmera."""
import os, sys, json, math, numpy as np
sys.path.insert(0, '.')
from PIL import Image, ImageFilter, ImageDraw
import ep, boneco as B
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../biblioteca-champions/elenco'); PASTA = {'ney': 'neymar', 'messi': 'messi'}
JOBS = {j['id']: j for j in json.load(open('../sala3d/jobs.json'))}
def lado_olha(im):
    """+1 se a figura olha para a direita da imagem (joelhos à frente do tronco), -1 se para a esquerda."""
    a = np.asarray(im)[..., 3] > 128; h = a.shape[0]; xs = np.arange(a.shape[1])
    cx = lambda r: (a[r] * xs).sum() / max(1, a[r].sum())
    tronco = cx(slice(int(.25 * h), int(.45 * h))); joelho = cx(slice(int(.55 * h), int(.7 * h)))
    return 1 if joelho > tronco else -1
def cena(fi, quais, saida, blur=0):
    j = JOBS[f'f{fi:05d}']; cam = B.Camera(j['cam'], j['alvo'], j['fov'])
    bg = Image.open(f'../sala3d/placas/f{fi:05d}_bg.png').convert('RGBA')
    if blur: bg = bg.filter(ImageFilter.GaussianBlur(blur))
    ep.CENA['k'] = 'sala'; ep.CENA['T'] = fi / 24
    figs = []
    for quem, (pose, ajuste) in quais.items():
        med = ep.corpo3d(quem); (x, _, z), yaw = ep.LUGAR[quem]; yaw += ajuste.get('yaw', 0)
        hp = B.altura_pelvis_sentado(med, 'sentado')
        jun = B.esqueleto(med, B.POSES['sentado'], raiz=(x, hp, z), yaw=yaw)
        frente = np.array([math.sin(math.radians(yaw)), 0, math.cos(math.radians(yaw))])
        pc = jun['pelvis']; vc = cam.c - pc; vc[1] = 0; vc /= np.linalg.norm(vc)
        ang = math.degrees(math.acos(np.clip(frente @ vc, -1, 1)))
        vista = 'frente' if ang < 22 else 'tres_quartos' if ang < 65 else 'lado' if ang < 120 else 'costas'
        im = Image.open(f'{E}/{PASTA[quem]}/vistas/{pose}_{vista}.png').convert('RGBA')
        # para onde ele olha NA TELA
        sx = cam.proj(pc + frente * 0.4)[0][0] - cam.proj(pc)[0][0]
        if vista in ('tres_quartos', 'lado') and np.sign(sx) != lado_olha(im): im = im.transpose(Image.FLIP_LEFT_RIGHT)
        topo = cam.proj(jun['topo'])[0]
        sola = cam.proj(((jun['tornozelo_e'] + jun['tornozelo_d']) / 2) * [1, 0, 1])[0]
        s = (sola[1] - topo[1]) / im.height
        im = im.resize((max(1, round(im.width * s)), round(im.height * s)), Image.LANCZOS)
        a = np.asarray(im)[..., 3] > 128; xs = np.arange(a.shape[1]); r = slice(0, int(.12 * a.shape[0]))
        hx = (a[r] * xs).sum() / a[r].sum()
        figs.append((cam.proj(pc)[1], quem, im, (round(topo[0] - hx), round(topo[1])), jun, vista, round(ang)))
    for _, quem, im, (x0, y0), jun, vista, ang in sorted(figs, key=lambda f: -f[0]):
        B.contato(bg, {'a': (jun['pelvis'][0], 0.405, jun['pelvis'][2] + 0.1)}, cam, ('a',), forca=70, raio=0.22)
        B.contato(bg, jun, cam, ('tornozelo_e', 'tornozelo_d'), forca=120, raio=0.12)
        lay = Image.new('RGBA', bg.size, (0, 0, 0, 0)); lay.paste(im, (x0, y0), im)
        bg.alpha_composite(ep.ilumina(lay)); print(fi, quem, vista, ang)
    try: bg.alpha_composite(Image.open(f'../sala3d/placas/f{fi:05d}_fg.png').convert('RGBA'))
    except FileNotFoundError: pass
    bg.convert('RGB').save(saida, quality=92)
S = sys.argv[1] if len(sys.argv) > 1 else '/tmp/'
cena(2030, {'messi': ('sentado', {}), 'ney': ('sentado_relaxado', {})}, S + 's3d_A.jpg', blur=2)
cena(2300, {'messi': ('sentado', {}), 'ney': ('sentado', {})}, S + 's3d_B.jpg')
cena(1640, {'messi': ('sentado', {}), 'ney': ('sentado', {})}, S + 's3d_C.jpg')
