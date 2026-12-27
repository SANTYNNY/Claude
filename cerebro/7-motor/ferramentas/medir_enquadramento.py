#!/usr/bin/env python3
"""Mede o enquadramento plano a plano (3-movimento/04-movimentos.md, "Enquadramento medido nos originais").
Uso: python3 medir_enquadramento.py <video.mp4> [<video2.mp4> ...] [--json saida.json] [--folha saida.jpg]
A cada 0,5 s pega um quadro, acha as cabeças (círculo branco com
contorno escuro) e mede: altura da maior cabeça / altura do quadro, centro dela (x, y) e número de cabeças.
Escala: CLOSE >= .30 · MEDIO-CLOSE .17–.30 · MEDIO .10–.17 · INTEIRO .05–.10 · GERAL < .05 ou sem cabeça."""
import sys, json, cv2, numpy as np
def planos(path):
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30; prev = None; cortes = [0]; fr = []; i = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        s = cv2.resize(f, (90, 160)); h = cv2.calcHist([cv2.cvtColor(s, cv2.COLOR_BGR2HSV)], [0, 1], None, [16, 8], [0, 180, 0, 256]); cv2.normalize(h, h)
        if prev is not None and cv2.compareHist(prev, h, cv2.HISTCMP_BHATTACHARYYA) > .42 and i - cortes[-1] > 8: cortes.append(i)
        prev = h; i += 1
    cortes.append(i); cap.release(); return cortes, fps
def cabecas(f):
    H, W = f.shape[:2]; hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 2] > 150) & (hsv[..., 1] < 95)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m); out = []
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if a < W * H * .0012 or w > W * .95: continue
        borda = x <= 1 or y <= 1 or x + w >= W - 1 or y + h >= H - 1
        if not (.6 < w / h < 1.9) or a / (w * h) < (.35 if borda else .45): continue
        # contorno escuro em volta
        anel = cv2.dilate((lab == k).astype(np.uint8), np.ones((9, 9), np.uint8)) - cv2.dilate((lab == k).astype(np.uint8), np.ones((3, 3), np.uint8))
        if anel.sum() == 0 or g[anel > 0].mean() > 110: continue
        hh = max(h, w * .97)   # chapéu, cabelo ou a borda do quadro cobrem o topo: a largura dá a altura real
        out.append((hh / H, (x + w / 2) / W, (y + h - hh / 2) / H))
    return sorted(out, reverse=True)
def escala(h):
    return 'CLOSE' if h >= .30 else 'MEDIO-CLOSE' if h >= .17 else 'MEDIO' if h >= .10 else 'INTEIRO' if h >= .05 else 'GERAL'
def medir(path, passo=.5):
    """amostra 1 quadro a cada `passo` s (o tempo em cada escala sai direto da contagem)"""
    cap = cv2.VideoCapture(path); fps = cap.get(cv2.CAP_PROP_FPS) or 30; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); res = []
    for q in range(int(fps * .3), n, max(1, int(fps * passo))):
        cap.set(cv2.CAP_PROP_POS_FRAMES, q); ok, f = cap.read()
        if not ok: continue
        c = cabecas(f); h = c[0][0] if c else 0
        res.append({'t': round(q / fps, 2), 'dur': passo, 'cab': round(h, 3), 'x': round(c[0][1], 2) if c else None, 'y': round(c[0][2], 2) if c else None, 'n': len(c), 'escala': escala(h), 'img': f})
    cap.release(); return res
def resumo(nome, R):
    E = ['CLOSE', 'MEDIO-CLOSE', 'MEDIO', 'INTEIRO', 'GERAL']; tot = sum(r['dur'] for r in R) or 1
    d = {e: round(sum(r['dur'] for r in R if r['escala'] == e) / tot, 2) for e in E}
    hs = [r['cab'] for r in R if r['cab']]; ys = [r['y'] for r in R if r['y']]
    return {'video': nome, 'planos': len(R), 'escala_tempo': d, 'cab_mediana': round(float(np.median(hs)), 3) if hs else 0, 'cab_y_mediana': round(float(np.median(ys)), 2) if ys else 0, 'dois_ou_mais': round(sum(r['dur'] for r in R if r['n'] >= 2) / tot, 2)}
if __name__ == '__main__':
    a = sys.argv[1:]; js = fo = None
    if '--json' in a: i = a.index('--json'); js = a[i + 1]; del a[i:i + 2]
    if '--folha' in a: i = a.index('--folha'); fo = a[i + 1]; del a[i:i + 2]
    tudo = []; imgs = []
    for p in a:
        R = medir(p); s = resumo(p.split('/')[-1], R); tudo.append({**s, 'planos_det': [{k: v for k, v in r.items() if k != 'img'} for r in R]}); print(json.dumps(s, ensure_ascii=False))
        imgs += [(r['img'], r['escala'], r['cab']) for r in R]
    if js: json.dump(tudo, open(js, 'w'), ensure_ascii=False, indent=1)
    if fo and imgs:
        th = []
        for im, e, h in imgs[::max(1,len(imgs)//120)][:120]:
            t = cv2.resize(im, (135, 240)); cv2.putText(t, f'{e} {h:.2f}', (3, 14), cv2.FONT_HERSHEY_SIMPLEX, .38, (0, 255, 255), 1); th.append(t)
        while len(th) % 12: th.append(np.zeros_like(th[0]))
        cv2.imwrite(fo, np.vstack([np.hstack(th[i:i + 12]) for i in range(0, len(th), 12)]))
